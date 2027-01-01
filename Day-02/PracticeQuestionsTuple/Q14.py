# Store city names in a dictionary keyed by (latitude, longitude) pairs and look one up. 
# Then show what happens when you try to use a list as the key.


t = {
     (40.71, -74.01):"New York",
     (51.51, -0.13): "London"

}

print(t[(40.71,-74.01)])

try:
  (t[[40.71,-74.01]]) = "Paris"
except TypeError as e:
  print(e)

(t[(40.71,-74.01)]) = "Paris" 


print(t)




