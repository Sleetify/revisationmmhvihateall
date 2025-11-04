using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace Ejer2C_
{
    internal class Program
    {
        static void Main(string[] args)
        {
            string[] productos = new string[10];
            int contador = 0;

            Console.WriteLine("===============================================");
            Console.WriteLine("\tREGISTRO DE PRODUCTOS ÚNICOS");
            Console.WriteLine("===============================================");
            Console.WriteLine("Ingrese los nombres de 10 productos");
            Console.WriteLine();

            while (contador < 10)
            {
                Console.Write("Producto " + (contador + 1) + ": ");
                string nombreProducto = Console.ReadLine();

                // Verificar si el producto ya existe
                bool existe = false;
                for (int i = 0; i < contador; i++)
                {
                    if (productos[i] == nombreProducto)
                    {
                        existe = true;
                        break;
                    }
                }

                if (existe)
                {
                    Console.WriteLine("ERROR: El producto ya existe. Ingrese otro nombre.");
                    Console.WriteLine();
                }
                else
                {
                    productos[contador] = nombreProducto;
                    contador++;
                    Console.WriteLine("Producto registrado exitosamente.");
                    Console.WriteLine();
                }
            }

            // Mostrar todos los productos registrados
            Console.Clear();
            Console.WriteLine("===============================================");
            Console.WriteLine("\tPRODUCTOS REGISTRADOS");
            Console.WriteLine("===============================================");

            for (int i = 0; i < 10; i++)
            {
                Console.WriteLine((i + 1) + ". " + productos[i]);
            }

            Console.WriteLine("===============================================");   
        }
    }
}
