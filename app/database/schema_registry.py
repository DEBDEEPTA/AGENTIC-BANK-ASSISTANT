SCHEMA_REGISTRY = {

    "active_customers": {

        "description":
            "Authentication table for bank customers.",

        "primary_key":
            "account_no",

        "columns": {

            "account_no":
                "Customer account number",

            "customer_id":
                "Unique customer identifier",

            "password":
                "Encrypted customer password",

            "phone_no":
                "Registered mobile number"
        }
    },

    "active_admins": {

        "description":
            "Authentication table for bank administrators.",

        "primary_key":
            "admin_id",

        "columns": {

            "admin_id":
                "Unique administrator identifier",

            "password":
                "Encrypted admin password"
        }
    },

    "customer_info": {

        "description":
            "Customer profile and KYC information.",

        "primary_key":
            "account_no",

        "foreign_keys": {
            "account_no":
                "active_customers.account_no"
        },

        "columns": {

            "account_no":
                "Customer account number",

            "customer_name":
                "Full name of customer",

            "email":
                "Registered email address",

            "phone_no":
                "Registered mobile number",

            "date_of_birth":
                "Customer date of birth",

            "gender":
                "Customer gender",

            "address":
                "Customer address",

            "city":
                "Customer city",

            "state":
                "Customer state",

            "pincode":
                "Customer pincode",

            "pan_no":
                "PAN number",

            "aadhaar_no":
                "Aadhaar number",

            "home_branch_code":
                "Home branch code",

            "home_branch_address":
                "Home branch address"
        }
    },

    "account_info": {

        "description":
            "Customer account financial summary.",

        "primary_key":
            "account_no",

        "foreign_keys": {
            "account_no":
                "active_customers.account_no"
        },

        "columns": {

            "account_no":
                "Customer account number",

            "net_balance":
                "Current available balance",

            "arrear_balance":
                "Outstanding arrear balance",

            "avg_monthly_balance":
                "Average monthly balance",

            "avg_quarterly_balance":
                "Average quarterly balance",

            "avg_yearly_balance":
                "Average yearly balance"
        }
    },

    "transaction_info": {

        "description":
            "Customer transaction history.",

        "primary_key":
            "transaction_id",

        "foreign_keys": {
            "account_no":
                "active_customers.account_no"
        },

        "columns": {

            "transaction_id":
                "Unique transaction identifier",

            "account_no":
                "Customer account number",

            "transaction_date":
                "Date and time of transaction",

            "transaction_type":
                "Debit or Credit",

            "amount":
                "Transaction amount",

            "balance_after_transaction":
                "Account balance after transaction",

            "remarks":
                "Transaction remarks"
        }
    }
}

def get_schema_context():
    return SCHEMA_REGISTRY