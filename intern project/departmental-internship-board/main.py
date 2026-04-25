from app import create_app

app = create_app()

if __name__ == '__main__':
    print("\n==============================================")
    print("🚀 Flask Server Starting...")
    print("👉 http://127.0.0.1:5000")
    print("👉 http://127.0.0.1:5000/test_mail")
    print("==============================================\n")

    app.run(debug=True)
