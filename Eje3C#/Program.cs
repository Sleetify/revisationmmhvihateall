using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace Eje3C_
{
    internal class Program
    {
        static void Main(string[] args)
        {
            // Declaración e inicialización de arreglos
            string[] Estudiante = { "Juan", "María", "Pedro", "Ana", "Luis" };
            double[] Promedio = { 15.5, 17.0, 12.5, 18.5, 14.0 };

            Console.WriteLine("===============================================");
            Console.WriteLine("\tMODIFICACIÓN DE PROMEDIOS");
            Console.WriteLine("===============================================");

            // Mostrar estudiantes disponibles
            Console.WriteLine("Estudiantes registrados:");
            for (int i = 0; i < 5; i++)
            {
                Console.WriteLine((i + 1) + ". " + Estudiante[i] + " - Promedio: " + Promedio[i]);
            }
            Console.WriteLine();

            // Buscar estudiante
            Console.Write("Ingrese el nombre del estudiante a buscar: ");
            string nombreBuscar = Console.ReadLine();

            bool encontrado = false;
            int posicion = -1;

            for (int i = 0; i < 5; i++)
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
                Console.WriteLine("Promedio actual: " + Promedio[posicion]);
                Console.WriteLine();

                // Ingresar nuevo promedio con validación
                double nuevoPromedio = -1;
                bool validado = false;

                while (!validado)
                {
                    Console.Write("Ingrese el nuevo promedio (0-20): ");
                    nuevoPromedio = Convert.ToDouble(Console.ReadLine());

                    if (nuevoPromedio >= 0 && nuevoPromedio <= 20)
                    {
                        validado = true;
                    }
                    else
                    {
                        Console.WriteLine("ERROR: El promedio debe estar entre 0 y 20.");
                        Console.WriteLine();
                    }
                }

                Promedio[posicion] = nuevoPromedio;
                Console.WriteLine();
                Console.WriteLine("Promedio modificado exitosamente.");
                
                Console.ReadKey();
                Console.Clear();

                // Mostrar datos actualizados
                Console.WriteLine();
                Console.WriteLine("===============================================");
                Console.WriteLine("\tDATOS ACTUALIZADOS");
                Console.WriteLine("===============================================");

                for (int i = 0; i < 5; i++)
                {
                    Console.WriteLine((i + 1) + ". " + Estudiante[i] + " - Promedio: " + Promedio[i]);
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
