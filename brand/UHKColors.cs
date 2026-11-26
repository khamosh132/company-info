// UHK Studios brand colours for Unity projects.
// Drop into Assets/Scripts/Brand/.
using UnityEngine;

public static class UHKColors
{
    public static readonly Color Navy   = Hex("#141B3A");
    public static readonly Color Orange = Hex("#FF7A12");
    public static readonly Color Blue   = Hex("#1E88FF");
    public static readonly Color Light  = Hex("#F5F6FA");
    public static readonly Color Dark   = Hex("#0A0F22");
    public static readonly Color White  = Color.white;

    static Color Hex(string hex)
    {
        ColorUtility.TryParseHtmlString(hex, out var c);
        return c;
    }
}
