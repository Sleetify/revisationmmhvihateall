using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace Ejer4C_
{
    internal class Program
    {
        static void Main(string[] args)
        {
            // Declaración e inicialización de arreglos
            string[] Estudiante = { "Juan", "María", "Pedro", "Ana", "Luis" };
            double[] Promedio = { 15.5, 17.0, 12.5, 18.5, 14.0 };
            int cantidad = 5;

            Console.WriteLine("===============================================");
            Console.WriteLine("\tELIMINACIÓN DE ESTUDIANTES");
            Console.WriteLine("===============================================");

            // Mostrar estudiantes disponibles
            Console.WriteLine("Estudiantes registrados:");
            for (int i = 0; i < cantidad; i++)
            {
                Console.WriteLine((i + 1) + ". " + Estudiante[i] + " - Promedio: " + Promedio[i]);
            }
            Console.WriteLine();

            // Buscar estudiante
            Console.Write("Ingrese el nombre del estudiante a eliminar: ");
            string nombreBuscar = Console.ReadLine();

            bool encontrado = false;
            int posicion = -1;

            for (int i = 0; i < cantidad; i++)
            {
                if (Estudiante[i] == nombreBuscar)
                {
                    encontrado = true;
                    posicion = i;
                    break;
                }
            }
            
            if (encontrado)
            {
                Console.WriteLine("Estudiante encontrado: " + Estudiante[posicion]);
                Console.WriteLine();

                // Desplazar elementos a la izquierda
                for (int j = posicion; j < cantidad - 1; j++)
                {
                    Estudiante[j] = Estudiante[j + 1];
                    Promedio[j] = Promedio[j + 1];
                }

                cantidad--;

                Console.WriteLine("Estudiante eliminado exitosamente.");

                Console.ReadKey();
                Console.Clear();

                // Mostrar datos actualizados
                Console.WriteLine();
                Console.WriteLine("===============================================");
                Console.WriteLine("\tESTUDIANTES RESTANTES");
                Console.WriteLine("===============================================");

                if (cantidad > 0)
                {
                    for (int i = 0; i < cantidad; i++)
                    {
                        Console.WriteLine((i + 1) + ". " + Estudiante[i] + " - Promedio: " + Promedio[i]);
                    }
                }
                else
                {
                    Console.WriteLine("No hay estudiantes registrados.");
                }
            }
            else
            {
                Console.WriteLine("ERROR: Estudiante no encontrado.");
            }
            
            Console.WriteLine("===============================================");   
        }
    }
}
