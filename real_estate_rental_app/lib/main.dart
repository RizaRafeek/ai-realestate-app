import 'package:flutter/material.dart';

void main() {
  runApp(const RentalApp());
}

class RentalApp extends StatelessWidget {
  const RentalApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Real Estate Rental App',
      home: const HomeScreen(),
    );
  }
}

class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  final List<Map<String, String>> properties = const [
    {
      'title': 'Apartment in Dubai',
      'image': 'https://images.unsplash.com/photo-1600585154340-be6161a56a0c',
    },
    {
      'title': 'Villa in Abu Dhabi',
      'image': 'https://images.unsplash.com/photo-1600607687939-ce8a6c25118c',
    },
    {
      'title': 'Studio in Sharjah',
      'image': 'https://images.unsplash.com/photo-1600210492486-724fe5c67fb0',
    },
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Property Rentals'),
      ),
      body: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Expanded(
            child: GridView.builder(
              itemCount: properties.length,
              gridDelegate:
                  const SliverGridDelegateWithFixedCrossAxisCount(
                crossAxisCount: 2,
              ),
              itemBuilder: (context, index) {
                return PropertyCard(
                  title: properties[index]['title']!,
                  image: properties[index]['image']!,
                );
              },
            ),
          ),
          Container(
            color: Colors.blue,
            padding: const EdgeInsets.all(16.0),
            margin: const EdgeInsets.all(16.0),
            child: const Text(
              'Welcome to the Real Estate Rental App',
            ),
          ),
          const Text('Apartments'),
          const Text('Villas'),
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceEvenly,
            children: [
              const Expanded(flex: 2, child: Text('Buy')),
              const Expanded(flex: 1, child: Text('Rent')),
              const Expanded(flex: 1, child: Text('Commercial')),
            ],
          ),
        ],
      ),
    );
  }
}

class PropertyCard extends StatelessWidget {
  const PropertyCard({
    super.key,
    required this.title,
    required this.image,
  });

  final String title;
  final String image;

  @override
  Widget build(BuildContext context) {
    return Card(
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        onTap: () {
          Navigator.push(
            context,
            MaterialPageRoute(
              builder: (context) => DetailsScreen(
                propertyName: title,
              ),
            ),
          );
        },
        child: Column(
          children: [
            Expanded(
              child: Image.network(
                image,
                width: double.infinity,
                fit: BoxFit.cover,
              ),
            ),
            Padding(
              padding: const EdgeInsets.all(8.0),
              child: Text(
                title,
                style: const TextStyle(
                  fontSize: 16.0,
                  fontWeight: FontWeight.bold,
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class DetailsScreen extends StatelessWidget {
  final String propertyName;

  const DetailsScreen({
    super.key,
    required this.propertyName,
  });

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Property Details'),
      ),
      body: Center(
        child: ElevatedButton(
          onPressed: () {
            Navigator.pop(context);
          },
          child: Text(propertyName),
        ),
      ),
    );
  }
}