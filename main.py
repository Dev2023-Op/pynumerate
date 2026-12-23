import cmd
import os
import sys
import modules
import runpy
import random
from colours import RED, GREEN, YELLOW, BLUE, BOLD, RESET

target = ""

def art():
	files = os.listdir(os.path.dirname(os.path.abspath(__file__)) + "/resources/art/")
	choice = os.path.dirname(os.path.abspath(__file__)) + "/resources/art/" + random.choice(files)
	with open(choice, "r") as file:
		print(RED + file.read() + RESET)
	

class Console(cmd.Cmd):
	prompt = f"{GREEN}({RED}pynumerate{GREEN})> {RESET}"
	
	def do_exit(self, arg):
		"""Exit pynumerate"""
		print("\nExiting")
		exit()
	
	def do_modules(self, arg):
		"""
		usage:
			modules [command] [options]

		subcommands:
			list:
				list the installed modules
				eg: modules list
			use:
				use a installed module
				eg: modules use [module] [options]
			help:
				get the help page of a module
				eg: modules help [module]
		"""
		global target
		args = arg.split()
		
		if args[0] == "use":
			original_args = sys.argv
			try:
				try:
					dir = os.path.dirname(os.path.abspath(__file__))
					
					script = dir + "/modules/" + args[1] + "/main.py"
					
					sys.argv = [script]

					i = 0
					a = True
					for item in args:
						if i == 0 or i == 1 or i == 3:
							i += 1
						elif i == 3:
							a = False
							sys.argv.append(item)
						else:
							sys.argv.append(item)

					if a == True and target != "":
						sys.argv.append(target)
				except IndexError:
					print(f"{YELLOW}[*] You are missing opptions. enter help if you need it{RESET}")
				try:
					runpy.run_path(script)
				except SystemExit as e:
					pass
			finally:
				sys.argv = original_args
		elif args[0] == "list":
			modules.list()
		elif args[0] == "help":
			try:
				modules.help(args[1])
			except IndexError:
				print("Usage: modules help [module]")
		else:
			modules.list()

	def do_clear(self, arg):
		"""Clear the terminal"""
		print("\033[H\033[2J", end="")

	def do_set(self, arg):
		"""
		Defines a reusable variable for all modules.
		
		Usage: set [variable] [value]

		Supported variables:
		- Target
		"""
		global target
		args = arg.split()
		allowed_vars = ["target"]

		c = False
		
		for item in allowed_vars:
			if item in args:
				c = True

		if c == True:
			if args[0] == "target":
				target = args[1]
			print(f"{GREEN}[*] Set {args[0]} to {args[1]}")
		else:
			print(f"{YELLOW}[*] You are missing arguments")
		
if __name__ == '__main__':
	try:
		art()
		Console().cmdloop()
	except KeyboardInterrupt:
		print()
		print(f"{RESET}exiting")
