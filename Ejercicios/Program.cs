using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace Ejercicios
{
    internal class Program
    {
        static void Main(string[] args)
        {
            // Declaración e inicialización de arreglos
            double[] PrecioProducto = { 12.50, 15.60, 20.40, 13.80, 16.0 };
            int[] Cantidad = { 20, 40, 35, 30, 25 };
            double[] Total = new double[5];

            // Cálculo de totales
            for (int i = 0; i < 5; i++)
            {
                Total[i] = PrecioProducto[i] * Cantidad[i];
            }

            // Mostrar resultados
            Console.WriteLine("===============================================");
            Console.WriteLine("\t\tREPORTE DE VENTAS");
            Console.WriteLine("===============================================");
            Console.WriteLine("Índice\tPrecio\t\tCantidad\tTotal");
            Console.WriteLine("-----------------------------------------------");

            for (int i = 0; i < 5; i++)
            {
                Console.WriteLine(i + "\t" + PrecioProducto[i] + "\t\t" +
                    Cantidad[i] + "\t\t" + Total[i]);
            }
            
            Console.WriteLine("===============================================");
        }
    }
}
