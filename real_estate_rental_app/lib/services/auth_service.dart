import 'package:http/http.dart' as http;
import '../config/api_config.dart';
import 'dart:convert';

class AuthService {

  Future<http.Response> registerUser(String username, String email, String password, String password2) async {
    final url = Uri.parse('${ApiConfig.baseUrl}/listing/register/');
    final data = Map<String, dynamic>();
    data['username'] = username;
    data['email'] = email;
    data['password'] = password;
    data['password2'] = password2;
    final body = jsonEncode(data);
    return http.post(url, headers: {'Content-Type': 'application/json'}, body: body);
  }
}