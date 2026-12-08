import 'dart:convert';
import 'package:http/http.dart' as http;
import 'package:flutter/material.dart';
import '../property.dart';

Future<List<Property>> fetchProperties() async {
  final response = await http.get(
    Uri.parse('http://127.0.0.1:8000/listing/listings/'),
    headers: {'Accept': 'application/json'},
  );

  if (response.statusCode == 200) {
    final data = jsonDecode(response.body) as Map<String, dynamic>;

    final List<dynamic> results = data['results'];

    return results.map((item) {
      return Property.fromJson(item as Map<String, dynamic>);
    }).toList();
  } else {
    throw Exception('Failed to load properties');
  }
}

class PropertyList extends StatelessWidget {
  const PropertyList({super.key});

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<List<Property>>(
      future: fetchProperties(),
      builder: (context, snapshot) {
        if (snapshot.hasData) {
          final properties = snapshot.data!;

          return GridView.builder(
            itemCount: properties.length,
            gridDelegate:
                const SliverGridDelegateWithFixedCrossAxisCount(
              crossAxisCount: 2,
            ),
            itemBuilder: (context, index) {
              return Card(
                child: Center(
                  child: Column(
                    children: [
                      Text(properties[index].title),
                      Text('Location: ${properties[index].location}'),
                      Text('Annual Rent: AED ${properties[index].pricePerYear.toString()}'),
                      Text('Bedrooms: ${properties[index].bedroomCount.toString()}'),
                      ]
                  )
                ),
              );
            },
          );
        } else if (snapshot.hasError) {
          return Text('${snapshot.error}');
        }

        return const Center(
          child: CircularProgressIndicator(),
        );
      },
    );
  }
}


