What is an API?
	API stands for Application Programming Interface.
	Important: An API acts as a communication interface between applications.
	
What is a REST API?
	REST stands for Representational State Transfer.
	REST is an architectural style that defines guidelines for designing web APIs.
	
What is JSON?
	JSON stands for JavaScript Object Notation.
	JSON is a lightweight data format used to exchange information between applications.
	It is easy for humans to read and easy for programming languages to process.
	
	Why do we use JSON?
		Because Angular, React, mobile applications, Python and many other technologies can understand JSON.
		
What is Django REST Framework?
	Django REST Framework (DRF) is a powerful third-party Python package built on top of Django for developing Web APIs.


Renderers
	A renderer converts API response data into a format that can be returned to the client.
	DRF needs to convert this data into an appropriate response format. This is the job of a renderer.
	
	DRF provides several renderers.
		Renderer					Purpose
		JSONRenderer				Returns JSON responses
		BrowsableAPIRenderer		Provides a browser-friendly API interface
		AdminRenderer				Provides an admin-like interface for certain API responses
		
Parsers
	A parser converts incoming request data into Python data that DRF can understand.
	
		Parser						Purpose
		JSONParser				Reads JSON request data
		FormParser				Reads HTML form-encoded data
		MultiPartParser			Reads multipart data, commonly used for file uploads

	JSONParser - Content-Type: application/json
	FormParser - Content-Type: application/x-www-form-urlencoded
	MultiPartParser - Content-Type: multipart/form-data

Renderer handles outgoing response data.
Parser handles incoming request data.

url parameter type:
		Converter			Meaning									Example
			int				Integer									<int:id>
			str				Non-empty string without /				<str:name>
			slug			Slug-style text							<slug:product>
			uuid			UUID value								<uuid:id>
			path			String that can include /				<path:location>
			
In normal Django, we commonly use:
	- HttpResponse – returns text or HTML.
	- JsonResponse – returns JSON data.
	
	- HttpResponse
		Suppose we want to create an endpoint that returns a simple message.
		like:
			from django.http import HttpResponse
			def home(request):
				return HttpResponse("Welcome to Customer Management System")
				
			When should you use HttpResponse?
				When you want to return simple text or an HTTP response body without DRF's API features.
				
	- JsonResponse
		suppose we want to return customer information in JSON format.
		like:
			from django.http import JsonResponse
			def customer_details(request):
				data = {'id': 1, 'name': 'Shiv', 'email': 'shiv@example.com', 'city': 'Pune'}
				return JsonResponse(data)
				
				output:
					{ "id": 1, "name": "Shiv", "email": "shiv@example.com", "city": "Pune"}
				
			JsonResponse and lists
				By default, JsonResponse expects a dictionary.
				For example, if you want to return a list:
					data = [{'id': 1, 'name': 'Shiv'}, {'id': 2, 'name': 'Parvati'}]
					return JsonResponse(data, safe=False)
				safe=False allows JsonResponse to return a list instead of only a dictionary.
				
In DRF, we commonly use:
	- Response 
		– returns Python data that DRF renders into JSON or another supported format.
		- example:
			from rest_framework.decorators import api_view
			from rest_framework.response import Response

			@api_view(['GET'])
			def customer_details_api(request):
				data = {'id': 1, 'name': 'Shiv', 'email': 'shiv@example.com', 'city': 'Pune'}
				return Response(data)
				
			output:
					{ "id": 1, "name": "Shiv", "email": "shiv@example.com", "city": "Pune"}
		- Notice that the JSON response looks the same. But DRF provides additional API features.

Difference between request.POST and request.data
	for request data we use 
		request.POST / request.body - django
		request.data - django rest
		
	request.POST:
		request.POST is primarily used for form-encoded POST data. It does not automatically parse a JSON request body.
		example:
			def customer_create(request):
				if request.method == 'POST':
					name = request.POST.get('name')
					email = request.POST.get('email')
					return JsonResponse({'name': name, 'email': email})
	
	request.data
		- DRF's request.data handles parsed request bodies such as JSON and form data, depending on the configured parsers.
		- DRF automatically parses the JSON body when the view accesses request.data.
		- like:
			from rest_framework.decorators import api_view
			from rest_framework.response import Response

			@api_view(['POST'])
			def customer_create_api(request):
				name = request.data.get('name')
				email = request.data.get('email')
				return Response({'name': name, 'email': email})

HTTP method handling: Django vs DRF
	Django
		You generally check the request method manually:
		like:
			from django.http import JsonResponse
			def customer_api(request):
				if request.method == 'GET':
					return JsonResponse({'message': 'GET request'})
				elif request.method == 'POST':
					return JsonResponse({'message': 'POST request'})
				return JsonResponse({'error': 'Method not allowed'}, status=405)
				
	DRF
		You can specify allowed methods using @api_view:
		like:
			from rest_framework.decorators import api_view
			from rest_framework.response import Response
			@api_view(['GET', 'POST'])
			def customer_api(request):
				if request.method == 'GET':
					return Response({'message': 'GET request'})
				elif request.method == 'POST':
					return Response({'message': 'POST request'})
					
		If someone sends a PUT request, DRF automatically returns 405 Method Not Allowed.
		

Important Serializer properties
You will frequently use these properties throughout your DRF development.
			Property							Purpose
		serializer.data					Returns serialized output
		serializer.is_valid()			Checks incoming data
		serializer.validated_data		Returns validated Python data
		serializer.errors				Returns validation errors
		serializer.save()				Saves data through the serializer's create() or update() method
		
SerializerMethodField - Calculate custom output
	This is a very useful DRF field.
	SerializerMethodField allows you to calculate a value using a method inside your serializer.
	Example: Calculate employee experience based on years of experience.
		
		
next lesson 10
all serilaizer fild issue (get call)



  