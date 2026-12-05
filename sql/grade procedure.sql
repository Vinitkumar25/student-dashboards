
CREATE OR REPLACE PROCEDURE CALCULATE_GRADE (
    P_STUDENT_ID IN VARCHAR2,
    P_SUBJECT_CODE IN VARCHAR2
)
AS
    V_MARKS NUMBER;
    V_MAX NUMBER;
    V_STATUS VARCHAR2(10);
    V_PERCENT NUMBER;
    V_GRADE VARCHAR2(2);
    V_RESULT VARCHAR2(10);

BEGIN

    SELECT MARKS_OBTAINED,
           MAX_MARKS,
           EXAM_STATUS
    INTO V_MARKS, V_MAX, V_STATUS
    FROM MARKS
    WHERE STUDENT_ID = P_STUDENT_ID
    AND SUBJECT_CODE = P_SUBJECT_CODE;

    IF V_STATUS = 'ABSENT' THEN

        V_PERCENT := 0;
        V_GRADE := 'AB';
        V_RESULT := 'FAIL';

    ELSE

        V_PERCENT := V_MARKS * 100 / V_MAX;

        IF V_PERCENT >= 90 THEN
            V_GRADE := 'A+';
        ELSIF V_PERCENT >= 80 THEN
            V_GRADE := 'A';
        ELSIF V_PERCENT >= 70 THEN
            V_GRADE := 'B';
        ELSIF V_PERCENT >= 60 THEN
            V_GRADE := 'C';
        ELSIF V_PERCENT >= 50 THEN
            V_GRADE := 'D';
        ELSE
            V_GRADE := 'F';
        END IF;

        IF V_PERCENT >= 40 THEN
            V_RESULT := 'PASS';
        ELSE
            V_RESULT := 'FAIL';
        END IF;

    END IF;

    MERGE INTO STUDENT_RESULTS R
    USING (
        SELECT P_STUDENT_ID SID,
               P_SUBJECT_CODE SCODE
        FROM DUAL
    ) X
    ON (
        R.STUDENT_ID = X.SID
        AND R.SUBJECT_CODE = X.SCODE
    )

    WHEN MATCHED THEN
        UPDATE SET
            R.PERCENTAGE = V_PERCENT,
            R.GRADE = V_GRADE,
            R.PASS_STATUS = V_RESULT

    WHEN NOT MATCHED THEN
        INSERT (
            STUDENT_ID,
            SUBJECT_CODE,
            PERCENTAGE,
            GRADE,
            PASS_STATUS
        )
        VALUES (
            P_STUDENT_ID,
            P_SUBJECT_CODE,
            V_PERCENT,
            V_GRADE,
            V_RESULT
        );

EXCEPTION
    WHEN NO_DATA_FOUND THEN
        RAISE_APPLICATION_ERROR(
            -20001,
            'Student or subject record not found'
        );

END;
/