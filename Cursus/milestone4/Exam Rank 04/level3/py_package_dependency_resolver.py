def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
	pendientes = {p: 0 for p in packages}
	dependientes = {p: [] for p in packages}

	for paquete, dependencias in packages.items():
		for dep in dependencias:
			if dep in packages:
				pendientes[paquete] += 1
				dependientes[dep].append(paquete)

	cola = sorted(p for p in packages if pendientes[p] == 0)
	resultado = []
	while cola:
		actual = cola.pop(0)
		resultado.append(actual)
		for sig in sorted(dependientes[actual]):
			pendientes[sig] -= 1
			if pendientes[sig] == 0:
				cola.append(sig)

	return resultado if len(resultado) == len(packages) else []

def main() -> int:
	print(package_dependency_resolver({"web": [], "api": [], "frontend": ["web"], "backend": ["api"]}))

if __name__ == "__main__":
	main()
