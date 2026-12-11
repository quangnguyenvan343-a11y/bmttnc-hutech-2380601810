from flask import Flask, request, jsonify
from cipher.rsa import RSACipher
from cipher.ecc import ECCCipher

app = Flask(__name__)

# RSA CIPHER ALGORITHM
rsa_cipher = RSACipher()


def load_keys_or_error():
    """Đọc khóa từ file. Trả về (private_key, public_key, None)
    hoặc (None, None, response_lỗi) nếu chưa tạo khóa."""
    try:
        private_key, public_key = rsa_cipher.load_keys()
        return private_key, public_key, None
    except FileNotFoundError:
        error = jsonify({'error': 'Keys not found. Please generate keys first'})
        return None, None, (error, 400)


@app.route('/api/rsa/generate_keys', methods=['GET'])
def rsa_generate_keys():
    rsa_cipher.generate_keys()
    return jsonify({'message': 'Keys generated successfully'})


@app.route('/api/rsa/encrypt', methods=['POST'])
def rsa_encrypt():
    data = request.json
    message = data['message']
    key_type = data['key_type']

    private_key, public_key, error = load_keys_or_error()
    if error:
        return error

    if key_type == 'public':
        key = public_key
    elif key_type == 'private':
        key = private_key
    else:
        return jsonify({'error': 'Invalid key type'}), 400

    try:
        encrypted_message = rsa_cipher.encrypt(message, key)
    except UnicodeEncodeError:
        return jsonify({'error': 'Message must contain ASCII characters only'}), 400
    except Exception as e:
        # Ví dụ: tin nhắn quá dài so với độ dài khóa (1024 bit ~ 117 byte)
        return jsonify({'error': 'Encryption failed: %s' % str(e)}), 400

    return jsonify({'encrypted_message': encrypted_message.hex()})


@app.route('/api/rsa/decrypt', methods=['POST'])
def rsa_decrypt():
    data = request.json
    ciphertext_hex = data['ciphertext']
    key_type = data['key_type']

    private_key, public_key, error = load_keys_or_error()
    if error:
        return error

    if key_type == 'public':
        key = public_key
    elif key_type == 'private':
        key = private_key
    else:
        return jsonify({'error': 'Invalid key type'}), 400

    try:
        ciphertext = bytes.fromhex(ciphertext_hex)
    except ValueError:
        return jsonify({'error': 'Ciphertext is not valid hex'}), 400

    decrypted_message = rsa_cipher.decrypt(ciphertext, key)
    if decrypted_message is False:
        return jsonify({
            'error': 'Decryption failed (wrong key or invalid ciphertext)'
        }), 400

    return jsonify({'decrypted_message': decrypted_message})


@app.route('/api/rsa/sign', methods=['POST'])
def rsa_sign_message():
    data = request.json
    message = data['message']

    private_key, _, error = load_keys_or_error()
    if error:
        return error

    try:
        signature = rsa_cipher.sign(message, private_key)
    except UnicodeEncodeError:
        return jsonify({'error': 'Message must contain ASCII characters only'}), 400

    return jsonify({'signature': signature.hex()})


@app.route('/api/rsa/verify', methods=['POST'])
def rsa_verify_signature():
    data = request.json
    message = data['message']
    signature_hex = data['signature']

    _, public_key, error = load_keys_or_error()
    if error:
        return error

    try:
        signature = bytes.fromhex(signature_hex)
    except ValueError:
        # Chữ ký không đúng định dạng hex thì coi là xác thực thất bại
        return jsonify({'is_verified': False})

    is_verified = rsa_cipher.verify(message, signature, public_key)
    return jsonify({'is_verified': is_verified})


# ECC CIPHER ALGORITHM
ecc_cipher = ECCCipher()


def load_ecc_keys_or_error():
    """Đọc khóa ECC. Trả về (private_key, public_key, None)
    hoặc (None, None, response_lỗi) nếu chưa tạo khóa."""
    try:
        private_key, public_key = ecc_cipher.load_keys()
        return private_key, public_key, None
    except FileNotFoundError:
        error = jsonify({'error': 'Keys not found. Please generate keys first'})
        return None, None, (error, 400)


@app.route('/api/ecc/generate_keys', methods=['GET'])
def ecc_generate_keys():
    ecc_cipher.generate_keys()
    return jsonify({'message': 'Keys generated successfully'})


@app.route('/api/ecc/sign', methods=['POST'])
def ecc_sign_message():
    data = request.json
    message = data['message']

    private_key, _, error = load_ecc_keys_or_error()
    if error:
        return error

    try:
        signature = ecc_cipher.sign(message, private_key)
    except UnicodeEncodeError:
        return jsonify({'error': 'Message must contain ASCII characters only'}), 400

    return jsonify({'signature': signature.hex()})


@app.route('/api/ecc/verify', methods=['POST'])
def ecc_verify_signature():
    data = request.json
    message = data['message']
    signature_hex = data['signature']

    _, public_key, error = load_ecc_keys_or_error()
    if error:
        return error

    try:
        signature = bytes.fromhex(signature_hex)
    except ValueError:
        # Chữ ký không đúng định dạng hex thì coi là xác thực thất bại
        return jsonify({'is_verified': False})

    is_verified = ecc_cipher.verify(message, signature, public_key)
    return jsonify({'is_verified': is_verified})


# main function
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
