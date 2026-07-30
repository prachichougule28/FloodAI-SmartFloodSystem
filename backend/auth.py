import bcrypt
import psycopg2
from database import get_connection


def register_user(
    full_name,
    email,
    phone,
    password
):

    conn = get_connection()
    cur = conn.cursor()

    try:

        hashed_password = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        )

        cur.execute(
            """
            INSERT INTO users
            (
                full_name,
                email,
                phone,
                password
            )
            VALUES (%s, %s, %s, %s)
            """,
            (
                full_name,
                email,
                phone,
                hashed_password.decode("utf-8")
            )
        )

        conn.commit()

        return True


    except psycopg2.errors.UniqueViolation:

        conn.rollback()

        return False


    except Exception as e:

        conn.rollback()

        print("Registration Error:", e)

        return False


    finally:

        cur.close()
        conn.close()



def login_user(
    email,
    password
):

    conn = get_connection()

    cur = conn.cursor()

    try:

        cur.execute(
            """
            SELECT
                id,
                full_name,
                password
            FROM users
            WHERE email=%s
            """,
            (email,)
        )

        user = cur.fetchone()


        if not user:

            return None


        stored_password = user[2]


        if bcrypt.checkpw(
            password.encode("utf-8"),
            stored_password.encode("utf-8")
        ):

            return user


        return None


    except Exception as e:

        print("Login Error:", e)

        return None


    finally:

        cur.close()
        conn.close()