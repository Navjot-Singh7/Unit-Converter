from tkinter import *
from tkinter  import ttk
 
#Convert length function
def convert_length():
	try:	
		if combo_box_fromlen.get() == "cm" and combo_box_tolen.get() == "m":
			result = float(enter_length.get())/100
			result = round(result,  2)
			length_output.set(f"{str(result)} m")

		elif combo_box_fromlen.get() == "cm" and combo_box_tolen.get() == "km":
			result = float(enter_length.get())/100000
			result = round(result,  2)
			length_output.set(f"{str(result)} km")
			
		elif combo_box_fromlen.get() == "cm" and combo_box_tolen.get() == "feet":
			result = float(enter_length.get())*0.0328084
			result = round(result,  2)
			length_output.set(f"{str(result)} feet")
			
		elif combo_box_fromlen.get() == "cm" and combo_box_tolen.get() == "inch":
			result = float(enter_length.get())*0.393701
			result = round(result,  2)
			length_output.set(f"{str(result)} inch")
			
		elif combo_box_fromlen.get() == "cm" and combo_box_tolen.get() == "mile":
			result = float(enter_length.get())/160934
			result = round(result,  2)
			length_output.set(f"{str(result)} miles")
			
		elif combo_box_fromlen.get() == "m" and combo_box_tolen.get() == "cm":
			result = float(enter_length.get())*100
			result = round(result,  2)
			length_output.set(f"{str(result)} cm")
			
		elif combo_box_fromlen.get() == "m" and combo_box_tolen.get() == "km":
			result = float(enter_length.get())/1000
			result = round(result,  2)
			length_output.set(f"{str(result)} km")
			
		elif combo_box_fromlen.get() == "m" and combo_box_tolen.get() == "feet":
			result = float(enter_length.get())*3.28084
			result = round(result,  2)
			length_output.set(f"{str(result)} feet")
			
		elif combo_box_fromlen.get() == "m" and combo_box_tolen.get() == "inch":
			result = float(enter_length.get())*39.3701
			result = round(result,  2)
			length_output.set(f"{str(result)} inch")
			
		elif combo_box_fromlen.get() == "m" and combo_box_tolen.get() == "mile":
			result = float(enter_length.get())/1609.34
			result = round(result,  2)
			length_output.set(f"{str(result)} miles")
			
		elif combo_box_fromlen.get() == "km" and combo_box_tolen.get() == "cm":
			result = float(enter_length.get())*100000
			result = round(result,  2)
			length_output.set(f"{str(result)} cm")
			
		elif combo_box_fromlen.get() == "km" and combo_box_tolen.get() == "m":
			result = float(enter_length.get())*1000
			result = round(result,  2)
			length_output.set(f"{str(result)} m")
			
		elif combo_box_fromlen.get() == "km" and combo_box_tolen.get() == "feet":
			result = float(enter_length.get())*3280.84
			result = round(result,  2)
			length_output.set(f"{str(result)} feet")
			
		elif combo_box_fromlen.get() == "km" and combo_box_tolen.get() == "inch":
			result = float(enter_length.get())*39370.1
			result = round(result,  2)
			length_output.set(f"{str(result)} inch")
			
		elif combo_box_fromlen.get() == "km" and combo_box_tolen.get() == "mile":
			result = float(enter_length.get())/1.60934
			result = round(result,  2)
			length_output.set(f"{str(result)} miles")
			
		elif combo_box_fromlen.get() == "feet" and combo_box_tolen.get() == "cm":
			result = float(enter_length.get())*30.48
			result = round(result,  2)
			length_output.set(f"{str(result)} cm")
			
		elif combo_box_fromlen.get() == "feet" and combo_box_tolen.get() == "m":
			result = float(enter_length.get())*0.3048
			result = round(result,  2)
			length_output.set(f"{str(result)} m")
			
		elif combo_box_fromlen.get() == "feet" and combo_box_tolen.get() == "km":
			result = float(enter_length.get())/3280.84
			result = round(result,  2)
			length_output.set(f"{str(result)} km")
			
		elif combo_box_fromlen.get() == "feet" and combo_box_tolen.get() == "inch":
			result = float(enter_length.get())*12
			result = round(result,  2)
			length_output.set(f"{str(result)} inch")
			
		elif combo_box_fromlen.get() == "feet" and combo_box_tolen.get() == "mile":
			result = float(enter_length.get())/5280
			result = round(result,  2)
			length_output.set(f"{str(result)} miles")
			
		elif combo_box_fromlen.get() == "inch" and combo_box_tolen.get() == "cm":
			result = float(enter_length.get())*2.54
			result = round(result,  2)
			length_output.set(f"{str(result)} cm")
			
		elif combo_box_fromlen.get() == "inch" and combo_box_tolen.get() == "m":
			result = float(enter_length.get())*0.0254
			result = round(result,  2)
			length_output.set(f"{str(result)} m")
			
		elif combo_box_fromlen.get() == "inch" and combo_box_tolen.get() == "km":
			result = float(enter_length.get())/39370.1
			result = round(result,  2)
			length_output.set(f"{str(result)} km")
			
		elif combo_box_fromlen.get() == "inch" and combo_box_tolen.get() == "feet":
			result = float(enter_length.get())/12
			result = round(result,  2)
			length_output.set(f"{str(result)} feet")
			
		elif combo_box_fromlen.get() == "inch" and combo_box_tolen.get() == "mile":
			result = float(enter_length.get())/63360
			result = round(result,  2)
			length_output.set(f"{str(result)} miles")
			
		elif combo_box_fromlen.get() == "mile" and combo_box_tolen.get() == "cm":
			result = float(enter_length.get())*160934
			result = round(result,  2)
			length_output.set(f"{str(result)} cm")
			
		elif combo_box_fromlen.get() == "mile" and combo_box_tolen.get() == "m":
			result = float(enter_length.get())*1609.34
			result = round(result,  2)
			length_output.set(f"{str(result)} m")
			
		elif combo_box_fromlen.get() == "mile" and combo_box_tolen.get() == "km":
			result = float(enter_length.get())*1.60934
			result = round(result,  2)
			length_output.set(f"{str(result)} km")
			
		elif combo_box_fromlen.get() == "mile" and combo_box_tolen.get() == "feet":
			result = float(enter_length.get())*5280
			result = round(result,  2)
			length_output.set(f"{str(result)} feet")
			
		elif combo_box_fromlen.get() == "mile" and combo_box_tolen.get() == "inch":
			result = float(enter_length.get())*63360
			result = round(result,  2)
			length_output.set(f"{str(result)} inch")
		
		elif combo_box_fromlen.get() == "cm" and combo_box_tolen.get() == "yard":
			result = float(enter_length.get()) / 91.4
			result = round(result, 2)
			length_output.set(f"{str(result)} yard")

		elif combo_box_fromlen.get() == "m" and combo_box_tolen.get() == "yard":
			result = float(enter_length.get()) / 0.9144
			result = round(result, 2)
			length_output.set(f"{str(result)} yard")

		elif combo_box_fromlen.get() == "km" and combo_box_tolen.get() == "yard":
			result = float(enter_length.get()) * 1093.61
			result = round(result, 2)
			length_output.set(f"{str(result)} yard")

		elif combo_box_fromlen.get() == "feet" and combo_box_tolen.get() == "yard":
			result = float(enter_length.get()) / 3
			result = round(result, 2)
			length_output.set(f"{str(result)} yard")

		elif combo_box_fromlen.get() == "inch" and combo_box_tolen.get() == "yard":
			result = float(enter_length.get()) / 36
			result = round(result, 2)
			length_output.set(f"{str(result)} yard")

		elif combo_box_fromlen.get() == "mile" and combo_box_tolen.get() == "yard":
			result = float(enter_length.get()) * 1760
			result = round(result, 2)
			length_output.set(f"{str(result)} yard")

		elif combo_box_fromlen.get() == "yard" and combo_box_tolen.get() == "cm":
			result = float(enter_length.get()) * 91.44
			result = round(result, 2)
			length_output.set(f"{str(result)} cm")

		elif combo_box_fromlen.get() == "yard" and combo_box_tolen.get() == "m":
			result = float(enter_length.get()) * 0.9144
			result = round(result, 2)
			length_output.set(f"{str(result)} m")

		elif combo_box_fromlen.get() == "yard" and combo_box_tolen.get() == "km":
			result = float(enter_length.get()) / 1093.61
			result = round(result, 2)
			length_output.set(f"{str(result)} km")

		elif combo_box_fromlen.get() == "yard" and combo_box_tolen.get() == "feet":
			result = float(enter_length.get()) * 3
			result = round(result, 2)
			length_output.set(f"{str(result)} feet")

		elif combo_box_fromlen.get() == "yard" and combo_box_tolen.get() == "inch":
			result = float(enter_length.get()) * 36
			result = round(result, 2)
			length_output.set(f"{str(result)} inch")

		elif combo_box_fromlen.get() == "yard" and combo_box_tolen.get() == "mile":
			result = float(enter_length.get()) / 1760
			result = round(result, 2)
			length_output.set(f"{str(result)} mile")
			  
		elif combo_box_fromlen.get() == "cm" and combo_box_tolen.get() == "cm":
			result = float(enter_length.get())
			length_output.set(f"{str(result)} cm")
		  		
		elif combo_box_fromlen.get() == "m" and combo_box_tolen.get() == "m":
			result = float(enter_length.get())
			length_output.set(f"{str(result)} m")
		  		
		elif combo_box_fromlen.get() == "km" and combo_box_tolen.get() == "km":
			result = float(enter_length.get())
			length_output.set(f"{str(result)} km")
		  		
		elif combo_box_fromlen.get() == "feet" and combo_box_tolen.get() == "feet":
			result = float(enter_length.get())
			length_output.set(f"{str(result)} feet")
		  		
		elif combo_box_fromlen.get() == "inch" and combo_box_tolen.get() == "inch":
			result = float(enter_length.get())
			length_output.set(f"{str(result)} inch")
		  		
		elif combo_box_fromlen.get() == "mile" and combo_box_tolen.get() == "mile":
			result = float(enter_length.get())
			length_output.set(f"{str(result)} mile")
		  		
		elif combo_box_fromlen.get() == "yard" and combo_box_tolen.get() == "yard":
			result = float(enter_length.get())
			length_output.set(f"{str(result)} yard")
	
	except ValueError :
		length_output.set("Invalid Input")

#clear length function 		
def clear_len():
	enter_length.delete(0,END)
	length_output.set("")

#Convert Temperature function 
def convert_temp():
	c = enter_temp.get()
	f = enter_temp.get()
	k = enter_temp.get()
	try:
		if combo_box_fromtemp.get() == "°C" and combo_box_totemp.get() == "°F":
			result = float(c) * 9/5 + 32
			result = round(result , 2)
			temp_output.set(f"{str(result)} °F")
			
		elif combo_box_fromtemp.get() == "°C" and combo_box_totemp.get() == "K":
			result = float(c) + 273.15
			result = round(result , 2)
			temp_output.set(f"{str(result)} K")
			
		elif combo_box_fromtemp.get() == "°F" and combo_box_totemp.get() == "°C":
			result = (float(f) - 32) * 5/9
			result = round(result , 2)
			temp_output.set(f"{str(result)} °C")
			
		elif combo_box_fromtemp.get() == "°F" and combo_box_totemp.get() == "K":
			result = (float(f) - 32) * 5/9 + 273.15
			result = round(result , 2)
			temp_output.set(f"{str(result)} K")
			
		elif combo_box_fromtemp.get() == "K" and combo_box_totemp.get() == "°C":
			result = float(k) - 273.15
			result = round(result , 2)
			temp_output.set(f"{str(result)} °C")
			
		elif combo_box_fromtemp.get() == "K" and combo_box_totemp.get() == "°F":
			result = (float(k) - 273.15) * 9/5 + 32
			result = round(result , 2)
			temp_output.set(f"{str(result)} °F")
			
		elif combo_box_fromtemp.get() == "°C" and combo_box_totemp.get() == "°C":
			result = float(c)
			temp_output.set(f"{str(result)} °C")
		
		elif combo_box_fromtemp.get() == "°F" and combo_box_totemp.get() == "°F":
			result = float(f)
			temp_output.set(f"{str(result)} °F")
			
		elif combo_box_fromtemp.get() == "K" and combo_box_totemp.get() == "K":
			result = float(k)
			temp_output.set(f"{str(result)} K")
				
	
	except ValueError:
			temp_output.set("Try to input\nvalid temperature")
			
			

#clear Temperature function
def clear_temp():
	enter_temp.delete(0, END)
	temp_output.set("")

# more Converters section
def more_converters():
	
# back to main window function 
	def back():
		window_2.destroy()

# Convert Weight logic function 		
	def convert_weight():
		input = enter_weight.get()
		
		try:
			if combo_box_fromweight.get() == "g" and combo_box_toweight.get() == "kg":
				output = float(input) / 1000
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} kg")
				
			elif combo_box_fromweight.get() == "g" and combo_box_toweight.get() == "mg":
				output = float(input) *1000
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} mg")
				
			elif combo_box_fromweight.get() == "g" and combo_box_toweight.get() == "mcg":
				output = float(input) * 1000000
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} mcg")
				
			elif combo_box_fromweight.get() == "g" and combo_box_toweight.get() == "tonne":
				output = float(input) / 1000000
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} tonne")
				
			elif combo_box_fromweight.get() == "g" and combo_box_toweight.get() == "pound":
				output = float(input) /453.592
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} pound")
				
			elif combo_box_fromweight.get() == "kg" and combo_box_toweight.get() == "g":
				output = float(input) * 1000
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} g")
				
			elif combo_box_fromweight.get() == "kg" and combo_box_toweight.get() == "mg":
				output = float(input) * 1000000
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} mg")
				
			elif combo_box_fromweight.get() == "kg" and combo_box_toweight.get() == "mcg":
				output = float(input) * 1000000000
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} mcg")
				
			elif combo_box_fromweight.get() == "kg" and combo_box_toweight.get() == "tonne":
				output = float(input) / 1000
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} tonne")
				
			elif combo_box_fromweight.get() == "kg" and combo_box_toweight.get() == "pound":
				output = float(input) * 2.20462
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} pound")
				
			elif combo_box_fromweight.get() == "g" and combo_box_toweight.get() == "pound":
				output = float(input) /453.592
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} pound")
				
			elif combo_box_fromweight.get() == "mg" and combo_box_toweight.get() == "g":
				output = float(input)  / 1000
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} g")
				
			elif combo_box_fromweight.get() == "mg" and combo_box_toweight.get() == "kg":
				output = float(input) /1000000
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} kg")
				
			elif combo_box_fromweight.get() == "mg" and combo_box_toweight.get() == "mcg":
				output = float(input) *1000
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} mcg")
				
			elif combo_box_fromweight.get() == "mg" and combo_box_toweight.get() == "tonne":
				output = float(input) / 1000000000
				output = round(output,  4)
				converted_weight_label.config(text=f"{str(output)} tonne")
				
			elif combo_box_fromweight.get() == "mg" and combo_box_toweight.get() == "pound":
				output = float(input) / 453592 
				output = round(output,  3)
				converted_weight_label.config(text=f"{str(output)} pound")
				
			elif combo_box_fromweight.get() == "mcg" and combo_box_toweight.get() == "g":
				output = float(input) / 1000000
				output = round(output,  3)
				converted_weight_label.config(text=f"{str(output)} g")
				
			elif combo_box_fromweight.get() == "mcg" and combo_box_toweight.get() == "kg":
				output = float(input) /1000000000
				output = round(output,  3)
				converted_weight_label.config(text=f"{str(output)} kg")
				
			elif combo_box_fromweight.get() == "mcg" and combo_box_toweight.get() == "mg":
				output = float(input) /1000
				output = round(output,  4)
				converted_weight_label.config(text=f"{str(output)} mg")
				
			elif combo_box_fromweight.get() == "mcg" and combo_box_toweight.get() == "tonne":
				output = float(input) / 1000000000000
				output = round(output,  5)
				converted_weight_label.config(text=f"{str(output)} tonne")
				
			elif combo_box_fromweight.get() == "mcg" and combo_box_toweight.get() == "pound":
				output = float(input) / 453592000
				output = round(output,  5)
				converted_weight_label.config(text=f"{str(output)} pound")
				
			elif combo_box_fromweight.get() == "tonne" and combo_box_toweight.get() == "g":
				output = float(input) * 1000000000
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} g")
				
			elif combo_box_fromweight.get() == "tonne" and combo_box_toweight.get() == "kg":
				output = float(input) * 1000
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} kg")
				
			elif combo_box_fromweight.get() == "tonne" and combo_box_toweight.get() == "mg":
				output = float(input) * 1000000000000
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} mg")
				
			elif combo_box_fromweight.get() == "tonne" and combo_box_toweight.get() == "mcg":
				output = float(input) * 1000000000000000
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} mcg")
				
			elif combo_box_fromweight.get() == "tonne" and combo_box_toweight.get() == "pound":
				output = float(input) * 2204.62
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} pound")
				
			elif combo_box_fromweight.get() == "pound" and combo_box_toweight.get() == "g":
				output = float(input) * 453.592
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} g")
				
			elif combo_box_fromweight.get() == "pound" and combo_box_toweight.get() == "kg":
				output = float(input) / 2.20462
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} kg")
				
			elif combo_box_fromweight.get() == "pound" and combo_box_toweight.get() == "mg":
				output = float(input) * 453592
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} mg")
				
			elif combo_box_fromweight.get() == "pound" and combo_box_toweight.get() == "mcg":
				output = float(input) * 453592000
				output = round(output,  2)
				converted_weight_label.config(text=f"{str(output)} mcg")
				
			elif combo_box_fromweight.get() == "pound" and combo_box_toweight.get() == "tonne":
				output = float(input) / 2204.62 
				output = round(output,  5)
				converted_weight_label.config(text=f"{str(output)} tonne")
				
			elif combo_box_fromweight.get() == combo_box_toweight.get():
				try:
					output = float(input) + 1
					output = output - 1
					converted_weight_label.config(text=f"{str(output)} {combo_box_toweight.get()}")
				except ValueError:
					converted_weight_label.config(text="Invalid Input")
				
		except ValueError:
			converted_weight_label.config(text="Invalid Input")
		
	
# clear Weight function 	
	def clear_weight():
		enter_weight.delete(0, END)
		converted_weight_label.config(text="")
		
# Convert time function 
	def convert_time():
		input = enter_time.get()
		from_time = combo_box_fromtime.get()
		to_time = combo_box_totime.get()
		
		try:
			if from_time == "sec" and to_time == "min":
				result = float(input) / 60
				result = round(result,  2)
				
			elif from_time == "sec" and to_time == "hrs":
				result = float(input) /3600
				result = round(result,  2)
				
			elif from_time == "sec" and to_time == "days":
				result = float(input) /86400
				result = round(result,  2)
				
			elif from_time == "sec" and to_time == "weeks":
				result = float(input) /604800
				result = round(result,  2)
				
			elif from_time == "sec" and to_time == "month":
				result = float(input) /2629743.83
				result = round(result,  2)
				
			elif from_time == "sec" and to_time == "years":
				result = float(input) /31556926
				result = round(result,  2)
				
			elif from_time == "min" and to_time == "sec":
				result = float(input) * 60
				result = round(result,  2)
				
			elif from_time == "min" and to_time == "hrs":
				result = float(input) / 60
				result = round(result,  2)
				
			elif from_time == "min" and to_time == "days":
				result = float(input) / 1440
				result = round(result,  2)
				
			elif from_time == "min" and to_time == "weeks":
				result = float(input) / 10080
				result = round(result,  2)
				
			elif from_time == "min" and to_time == "month":
				result = float(input) / 43800
				result = round(result,  2)
				
			elif from_time == "min" and to_time == "years":
				result = float(input) / 525600
				result = round(result,  2)
				
			elif from_time == "hrs" and to_time == "sec":
				result = float(input) * 3600
				result = round(result,  2)
				
			elif from_time == "hrs" and to_time == "min":
				result = float(input) * 60
				result = round(result,  2)
				
			elif from_time == "hrs" and to_time == "days":
				result = float(input) / 24
				result = round(result,  2)
				
			elif from_time == "hrs" and to_time == "weeks":
				result = float(input) / 168
				result = round(result,  2)
				
			elif from_time == "hrs" and to_time == "month":
				result = float(input) / 720
				result = round(result,  2)
				
			elif from_time == "hrs" and to_time == "years":
				result = float(input) / 8760
				result = round(result,  2)
				
			elif from_time == "days" and to_time == "sec":
				result = float(input) * 86400
				result = round(result,  2)
				
			elif from_time == "days" and to_time == "min":
				result = float(input) * 1440
				result = round(result,  2)
				
			elif from_time == "days" and to_time == "hrs":
				result = float(input) * 24
				result = round(result,  2)
				
			elif from_time == "days" and to_time == "weeks":
				result = float(input) / 7
				result = round(result,  2)
				
			elif from_time == "days" and to_time == "month":
				result = float(input) / 30
				result = round(result,  2)
				
			elif from_time == "days" and to_time == "years":
				result = float(input) / 365
				result = round(result,  2)
				
			elif from_time == "weeks" and to_time == "sec":
				result = float(input) * 604800
				result = round(result,  2)
				
			elif from_time == "weeks" and to_time == "min":
				result = float(input) * 10080
				result = round(result,  2)
				
			elif from_time == "weeks" and to_time == "hrs":
				result = float(input) * 168
				result = round(result,  2)
				
			elif from_time == "weeks" and to_time == "days":
				result = float(input) * 7
				result = round(result,  2)
				
			elif from_time == "weeks" and to_time == "month":
				result = float(input) / 4
				result = round(result,  2)
				
			elif from_time == "weeks" and to_time == "years":
				result = float(input) / 52
				result = round(result,  2)
			
			elif from_time == "month" and to_time == "sec":
				result = float(input) * 2629743.83
				result = round(result,  2)
				
			elif from_time == "month" and to_time == "min":
				result = float(input) * 43800
				result = round(result,  2)
				
			elif from_time == "month" and to_time == "hrs":
				result = float(input) * 720
				result = round(result,  2)
				
			elif from_time == "month" and to_time == "days":
				result = float(input) * 30
				result = round(result,  2)
			
			elif from_time == "month" and to_time == "weeks":
				result = float(input) *  4
				result = round(result,  2)
				
			elif from_time == "month" and to_time == "years":
				result = float(input) * 12
				result = round(result,  2)
				
			elif from_time == "years" and to_time == "sec":
				result = float(input) * 31556926
				result = round(result,  2)
				
			elif from_time == "years" and to_time == "min":
				result = float(input) * 525600
				result = round(result,  2)
				
			elif from_time == "years" and to_time == "hrs":
				result = float(input) * 8760
				result = round(result,  2)
				
			elif from_time == "years" and to_time == "days":
				result = float(input) * 365
				result = round(result,  2)
				
			elif from_time == "years" and to_time == "weeks":
				result = float(input) * 52
				result = round(result,  2)
				
			elif from_time == "years" and to_time == "month":
				result = float(input) * 12
				result = round(result,  2)
				
			else:
				result = float(input) + 1
				result = result- 1
				
			converted_time_label.config(text=f"{str(result)} {to_time}")
			
				
		except ValueError :
				converted_time_label.config(text="Invalid Input")
				
# clear time function 		
	def clear_time():
				enter_time.delete(0, END)
				converted_time_label.config(text="")
				
	if theme_selected.get() == 1:
		
		window_2 = Tk()
		window_2.title("More Converters")
		window_2.config(bg="white")
		window_2.geometry("500x600")
		window_2.resizable(False , False)
	
		weight_units = ["g", "kg", "mg", "mcg", "tonne", "pound"]
		time_units = ["sec", "min", "hrs", "days","weeks","month", "years"]
	
	# Convert Weight section 	
		back_button = Button(window_2,text="Back", font=("arial",8,"bold"), bg="white" , fg="gold", command=back, relief=RAISED, bd=5, highlightbackground="gold", activebackground="white", activeforeground="gold")
		back_button.pack(anchor="nw")
	
		convert_weight_title = Label(window_2 , text="Convert Weight :", font=("arial", 15 ,"bold"),pady=35,bg="white", fg="black")
		convert_weight_title.pack()
	
		frame_3 = Frame(window_2,bg="white" )
		frame_3.pack()
	
		enter_weight = Entry(frame_3 , font=("arial",9), bg="white",fg="black")
		enter_weight.grid(row=0 , column=0)
	
		combo_box_fromweight = ttk.Combobox(frame_3, values=weight_units,width=4,height=10,  state="readonly")
		combo_box_fromweight.grid(row=0 ,column=1)
		combo_box_fromweight.set(weight_units[0])
	
		to_label = Label(frame_3 , text="To:",bg="white", fg="black")
		to_label.grid(row=0,column=2)
	
		combo_box_toweight = ttk.Combobox(frame_3, values=weight_units,width=4,height=10, state="readonly")
		combo_box_toweight.grid(row=0 ,column=3)
		combo_box_toweight.set(weight_units[1])
	
		converted_weight_label = Label(frame_3, text="", width=25,height=2, bg="gray",font=("arial",7,"bold"),fg="white", relief=RIDGE ,bd=4)
		converted_weight_label.grid(row=1 , columnspan=5, sticky="ne")
	
		convert_weight_button = Button(frame_3, text="Convert", font=("arial",8,"bold"), bg="white" , fg="black", command=convert_weight, relief=RAISED, bd=3)
		convert_weight_button.grid(row=1,column=0, sticky="nw")
	
		clear_weight_button = Button(frame_3,  text="Clear", font=("arial",8,"bold"), bg="white", fg="black", command=clear_weight , relief=RAISED, bd=3, padx=51)
		clear_weight_button.grid(row=2,column=0,sticky="nw")
	
	# Convert time section 
		convert_time_title = Label(window_2 , text="Convert Time :", font=("arial", 15 ,"bold"),pady=35,bg="white", fg="black")
		convert_time_title.pack()
	
		frame_4 = Frame(window_2,bg="white" )
		frame_4.pack()
	
		enter_time = Entry(frame_4 , font=("arial",9), bg="white",fg="black")
		enter_time.grid(row=0 , column=0)
	
		combo_box_fromtime = ttk.Combobox(frame_4, values=time_units,width=4,height=10,  state="readonly")
		combo_box_fromtime.grid(row=0 ,column=1)
		combo_box_fromtime.set(time_units[0])
	
		to_label = Label(frame_4 , text="To:",bg="white", fg="black")
		to_label.grid(row=0,column=2)
	
		combo_box_totime = ttk.Combobox(frame_4, values=time_units,width=4,height=10, state="readonly")
		combo_box_totime.grid(row=0 ,column=3)
		combo_box_totime.set(time_units[1])
	
		converted_time_label = Label(frame_4, text="", width=25,height=2, bg="gray",font=("arial",7,"bold"),fg="white", relief=RIDGE ,bd=4)
		converted_time_label.grid(row=1 , columnspan=5, sticky="ne")
	
		convert_time_button = Button(frame_4, text="Convert", font=("arial",8,"bold"), bg="white" , fg="black", command=convert_time, relief=RAISED, bd=3)
		convert_time_button.grid(row=1,column=0, sticky="nw")
	
		clear_time_button = Button(frame_4,  text="Clear", font=("arial",8,"bold"), bg="white", fg="black", command=clear_time , relief=RAISED, bd=3, padx=51)
		clear_time_button.grid(row=2,column=0,sticky="nw")
	
		window_2.mainloop()
		
	else:
		window_2 = Tk()
		window_2.title("More Converters")
		window_2.config(bg="black")
		window_2.geometry("500x600")
		window_2.resizable(False , False)
	
		weight_units = ["g", "kg", "mg", "mcg", "tonne", "pound"]
		time_units = ["sec", "min", "hrs", "days","weeks","month", "years"]
	
	# Convert Weight section 	
		back_button = Button(window_2,text="Back", font=("arial",8,"bold"), bg="black" , fg="gold", command=back, relief=RAISED, bd=5, highlightbackground="gold", activebackground="black", activeforeground="gold")
		back_button.pack(anchor="nw")
	
		convert_weight_title = Label(window_2 , text="Convert Weight :", font=("arial", 15 ,"bold"),pady=35,bg="black", fg="white")
		convert_weight_title.pack()
	
		frame_3 = Frame(window_2,bg="black" )
		frame_3.pack()
	
		enter_weight = Entry(frame_3 , font=("arial",9), bg="black",fg="white")
		enter_weight.grid(row=0 , column=0)
	
		combo_box_fromweight = ttk.Combobox(frame_3, values=weight_units,width=4,height=10,  state="readonly")
		combo_box_fromweight.grid(row=0 ,column=1)
		combo_box_fromweight.set(weight_units[0])
	
		to_label = Label(frame_3 , text="To:",bg="black", fg="white")
		to_label.grid(row=0,column=2)
	
		combo_box_toweight = ttk.Combobox(frame_3, values=weight_units,width=4,height=10, state="readonly")
		combo_box_toweight.grid(row=0 ,column=3)
		combo_box_toweight.set(weight_units[1])
	
		converted_weight_label = Label(frame_3, text="", width=25,height=2, bg="gray",font=("arial",7,"bold"),fg="black", relief=RIDGE ,bd=4)
		converted_weight_label.grid(row=1 , columnspan=5, sticky="ne")
	
		convert_weight_button = Button(frame_3, text="Convert", font=("arial",8,"bold"), bg="black" , fg="white", command=convert_weight, relief=RAISED, bd=3)
		convert_weight_button.grid(row=1,column=0, sticky="nw")
	
		clear_weight_button = Button(frame_3,  text="Clear", font=("arial",8,"bold"), bg="black", fg="white", command=clear_weight , relief=RAISED, bd=3, padx=51)
		clear_weight_button.grid(row=2,column=0,sticky="nw")
	
	# Convert time section 
		convert_time_title = Label(window_2 , text="Convert Time :", font=("arial", 15 ,"bold"),pady=35,bg="black", fg="white")
		convert_time_title.pack()
	
		frame_4 = Frame(window_2,bg="black" )
		frame_4.pack()
	
		enter_time = Entry(frame_4 , font=("arial",9), bg="black",fg="white")
		enter_time.grid(row=0 , column=0)
	
		combo_box_fromtime = ttk.Combobox(frame_4, values=time_units,width=4,height=10,  state="readonly")
		combo_box_fromtime.grid(row=0 ,column=1)
		combo_box_fromtime.set(time_units[0])
	
		to_label = Label(frame_4 , text="To:",bg="black", fg="white")
		to_label.grid(row=0,column=2)
	
		combo_box_totime = ttk.Combobox(frame_4, values=time_units,width=4,height=10, state="readonly")
		combo_box_totime.grid(row=0 ,column=3)
		combo_box_totime.set(time_units[1])
	
		converted_time_label = Label(frame_4, text="", width=25,height=2, bg="gray",font=("arial",7,"bold"),fg="black", relief=RIDGE ,bd=4)
		converted_time_label.grid(row=1 , columnspan=5, sticky="ne")
	
		convert_time_button = Button(frame_4, text="Convert", font=("arial",8,"bold"), bg="black" , fg="white", command=convert_time, relief=RAISED, bd=3)
		convert_time_button.grid(row=1,column=0, sticky="nw")
	
		clear_time_button = Button(frame_4,  text="Clear", font=("arial",8,"bold"), bg="black", fg="white", command=clear_time , relief=RAISED, bd=3, padx=51)
		clear_time_button.grid(row=2,column=0,sticky="nw")
	
		window_2.mainloop()


def change_light_theme():
	
	window.config(bg="white")
	
	# theme for length section
	title.config(bg="white", fg="black")
	convert_length_title.config(bg="white", fg="black")
	frame_1.config(bg="white")
	enter_length.config(bg="white", fg="black")
	to_label_1.config(bg="white", fg="black")
	converted_length_label.config(fg="white")
	convert_len_button.config(bg="white",fg="black")
	clear_len_button.config(bg="white",fg="black")
	
	#theme for temperature section
	convert_temperature_title.config(bg="white",fg="black")
	frame_2.config(bg="white")
	enter_temp.config(bg="white",fg="black")
	to_label_2.config(bg="white",fg="black")
	converted_temp_label.config(fg="white")
	convert_temp_button.config(bg="white", fg="black")
	clear_temp_button.config(bg="white", fg="black")
	
	#more Conveter theme
	more_converter.config(bg="white", fg="black")
	# theme for theme options
	change_theme_label.config(bg="white",fg="black")
	r1.config(bg="white", fg="black", selectcolor="white")
	r2.config(bg="white",fg="black",selectcolor="white")
	
def change_dark_theme():
	
	window.config(bg="black")
	# theme for length section
	title.config(bg="black", fg="white")
	convert_length_title.config(bg="black", fg="white")
	frame_1.config(bg="black")
	enter_length.config(bg="black", fg="white")
	to_label_1.config(bg="black", fg="white")
	converted_length_label.config(fg="black")
	convert_len_button.config(bg="black",fg="white")
	clear_len_button.config(bg="black",fg="white")
	
	#theme for temperature section
	convert_temperature_title.config(bg="black",fg="white")
	frame_2.config(bg="black")
	enter_temp.config(bg="black",fg="white")
	to_label_2.config(bg="black",fg="white")
	converted_temp_label.config(fg="black")
	convert_temp_button.config(bg="black", fg="white")
	clear_temp_button.config(bg="black", fg="white")
	
	#more Conveter theme
	more_converter.config(bg="black", fg="white")
	# theme for theme options
	change_theme_label.config(bg="black",fg="white")
	r1.config(bg="black", fg="white", selectcolor="black")
	r2.config(bg="black",fg="white",selectcolor="black")


#Unit Converter introduction section

window = Tk()
window.config(bg="black")
window.geometry("500x650")
window.minsize(500,700)
window.maxsize(500,700)
window.title("Unit Converter")
window.resizable(False , False)

length_units = ["cm", "m", "km","feet","inch","mile", "yard"]
default_length = StringVar()
default_length.set(length_units[0])
to_convert_length = StringVar()
to_convert_length.set(length_units[1])

temp_units = ["°C" , "°F" , "K"]
default_temp = StringVar()
default_temp.set(temp_units[0])
to_convert_temp = StringVar()
to_convert_temp.set(temp_units[1])

#-----------------------------------------------------
#converted output section
length_output = StringVar()
temp_output = StringVar()
#-----------------------------------------------------


title = Label(window , text="Unit Converter", font=("AndroidClock",20,"underline"),bg="black", pady=10,fg="white")
title.pack()

#Convert length section 

convert_length_title = Label(window , text="Convert Length :", font=("arial", 15 ,"bold"),pady=35,bg="black", fg="white")
convert_length_title.pack()

frame_1 = Frame(window,bg="black" )
frame_1.pack()

enter_length = Entry(frame_1 , font=("arial",9), bg="black",fg="white")
enter_length.grid(row=0 , column=0)

combo_box_fromlen = ttk.Combobox(frame_1, values=length_units,width=4,height=10, textvariable=default_length, state="readonly")
combo_box_fromlen.grid(row=0 ,column=1)

to_label_1 = Label(frame_1 , text="To:",bg="black", fg="white")
to_label_1.grid(row=0,column=2)

combo_box_tolen = ttk.Combobox(frame_1, values=length_units,width=4,height=10, textvariable=to_convert_length, state="readonly")
combo_box_tolen.grid(row=0 ,column=3)

converted_length_label = Label(frame_1, textvariable=length_output , width=25,height=2, bg="gray",font=("arial",7,"bold"),fg="black", relief=RIDGE ,bd=4)
converted_length_label.grid(row=1 , columnspan=5, sticky="ne")

convert_len_button = Button(frame_1, text="Convert", font=("arial",8,"bold"), bg="black" , fg="white", command=convert_length, relief=RAISED, bd=3)
convert_len_button.grid(row=1,column=0, sticky="nw")

clear_len_button = Button(frame_1,  text="Clear", font=("arail",8,"bold"), bg="black", fg="white", command=clear_len , relief=RAISED, bd=3, padx=51)
clear_len_button.grid(row=2,column=0,sticky="nw")

#Convert temperature section 

convert_temperature_title = Label(window , text="Convert Temperature :", font=("arial", 15 ,"bold"),pady=35,bg="black", fg="white")
convert_temperature_title.pack()

frame_2 = Frame(window,bg="black" )
frame_2.pack()

enter_temp = Entry(frame_2 , font=("arial",9), bg="black",fg="white")
enter_temp.grid(row=0 , column=0)

combo_box_fromtemp = ttk.Combobox(frame_2, values=temp_units,width=4,height=10, textvariable=default_temp, state="readonly")
combo_box_fromtemp.grid(row=0 ,column=1)

to_label_2 = Label(frame_2 , text="To:",bg="black", fg="white")
to_label_2.grid(row=0,column=2)

combo_box_totemp = ttk.Combobox(frame_2, values=temp_units,width=4,height=10, textvariable=to_convert_temp, state="readonly")
combo_box_totemp.grid(row=0 ,column=3)

converted_temp_label = Label(frame_2, textvariable=temp_output , width=25,height=2, bg="gray",font=("arial",7,"bold"),fg="black", relief=RIDGE ,bd=4)
converted_temp_label.grid(row=1 , columnspan=5, sticky="ne")

convert_temp_button = Button(frame_2, text="Convert", font=("arial",8,"bold"), bg="black" , fg="white", command=convert_temp, relief=RAISED, bd=3)
convert_temp_button.grid(row=1,column=0, sticky="nw")

clear_temp_button = Button(frame_2,  text="Clear", font=("arail",8,"bold"), bg="black", fg="white", command=clear_temp , relief=RAISED, bd=3, padx=51)
clear_temp_button.grid(row=2,column=0,sticky="nw")

# more Converters section 

more_converter = Button(window , text="Explore More Converters", font=("arial",8,"bold"), bg="black", fg="white", command=more_converters, relief=RAISED, bd=3)
more_converter.place(relx=0.5, y=500, anchor=CENTER)

#change theme of unit Converter

theme_selected = IntVar()

change_theme_label = Label(window, text="Theme :", font=("arial",9,"bold"), bg="black", fg="white")
change_theme_label.place(relx=0.2,rely=0.8, anchor=CENTER)

r1 = Radiobutton(window, text="Light", font=("arial", 9, "bold"), command=change_light_theme, variable=theme_selected, value=1, bg="black", fg="white",  selectcolor= "black")
r1.place(relx=.2, rely=0.85, anchor=CENTER)

r2 = Radiobutton(window, text="Dark", font=("arial", 9, "bold"), command=change_dark_theme, variable=theme_selected, value=2,bg="black",fg="white", padx=5, selectcolor="black")
r2.place(relx=.2, rely=.9, anchor=CENTER)

window.mainloop()
