class Property {
  final int id;
  final String title;
  final String description;
  final String propertyType;
  final int bedroomCount;
  final String location;
  final double pricePerYear;

  const Property({
    required this.id,
    required this.title,
    required this.description,
    required this.propertyType,
    required this.bedroomCount,
    required this.location,
    required this.pricePerYear,
  });

  factory Property.fromJson(Map<String, dynamic> json) {
    return Property(
      id: json['id'] as int,
      title: json['title'] as String,
      description: json['description'] as String,
      propertyType: json['property_type'] as String,
      bedroomCount: json['bedroom_count'] as int,
      location: json['location'] as String,
      pricePerYear: double.parse(json['price_per_year'] as String),
    );
  }
}