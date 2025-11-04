using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace Ejer5C_
{
    internal class Program
    {
        static void Main(string[] args)
        {
            string[] DNI = new string[10];
            string[] Nombres = new string[10];
            string[] Telefono = new string[10];
            int contador = 0;

            Console.WriteLine("===============================================");
            Console.WriteLine("\tSISTEMA DE GESTIÓN DE CLIENTES");
            Console.WriteLine("===============================================");
            Console.WriteLine("Registre hasta 10 clientes");
            Console.WriteLine();

            while (contador < 10)
            {
                Console.WriteLine("--- Cliente " + (contador + 1) + " ---");

                // Ingresar y validar DNI
                string dniNuevo = "";
                bool dniValido = false;

                while (!dniValido)
                {
                    Console.Write("Ingrese DNI (8 dígitos): ");
                    dniNuevo = Console.ReadLine();

                    // Verificar longitud
                    if (dniNuevo.Length != 8)
                    {
                        Console.WriteLine("ERROR: El DNI debe tener 8 dígitos.");
                        continue;
                    }
                    
                    // Verificar si ya existe
                    bool existe = false;
                    for (int i = 0; i < contador; i++)
                    {
                        if (DNI[i] == dniNuevo)
                        {
                            existe = true;
                            break;
                        }
                    }
                    
                    if (existe)
                    {
                        Console.WriteLine("ERROR: El DNI ya está registrado.");
                    }
                    else
                    {
                        dniValido = true;
                    }
                }

                // Ingresar y validar Teléfono
                string telefonoNuevo = "";
                bool telefonoValido = false;

                while (!telefonoValido)
                {
                    Console.Write("Ingrese Teléfono (9 dígitos): ");
                    telefonoNuevo = Console.ReadLine();

                    // Verificar longitud
                    if (telefonoNuevo.Length != 9)
                    {
                        Console.WriteLine("ERROR: El teléfono debe tener 9 dígitos.");
                        continue;
                    }
                    
                    // Verificar si ya existe
                    bool existe = false;
                    for (int i = 0; i < contador; i++)
                    {
                        if (Telefono[i] == telefonoNuevo)
                        {
                            existe = true;
                            break;
                        }
                    }
                    
                    if (existe)
                    {
                        Console.WriteLine("ERROR: El teléfono ya está registrado.");
                    }
                    else
                    {
                        telefonoValido = true;
                    }
                }

                // Ingresar Nombres
                Console.Write("Ingrese Nombres completos: ");
                string nombresNuevo = Console.ReadLine();

                // Guardar datos
                DNI[contador] = dniNuevo;
                Telefono[contador] = telefonoNuevo;
                Nombres[contador] = nombresNuevo;
                contador++;

                Console.WriteLine("Cliente registrado exitosamente.");
                Console.WriteLine();

                // Preguntar si desea continuar
                if (contador < 10)
                {
                    Console.Write("¿Desea registrar otro cliente? (S/N): ");
                    string respuesta = Console.ReadLine().ToUpper();
                    Console.WriteLine();
                    
                    if (respuesta != "S")
                    {
                        break;
                    }
                }
            }

            // Mostrar todos los clientes registrados
            Console.WriteLine("===============================================");
            Console.WriteLine("\tCLIENTES REGISTRADOS");
            Console.WriteLine("===============================================");
            Console.WriteLine("DNI\t\tNombres\t\t\t\tTeléfono");
            Console.WriteLine("-----------------------------------------------");
            
            for (int i = 0; i < contador; i++)
            {
                Console.WriteLine(DNI[i] + "\t" + Nombres[i] + "\t\t" + Telefono[i]);
            }
            
            Console.WriteLine("===============================================");
            Console.WriteLine("Total de clientes registrados: " + contador);
            Console.WriteLine("===============================================");   
        }
    }
}
