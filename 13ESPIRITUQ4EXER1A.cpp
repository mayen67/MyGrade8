#include <iostream>
#include <vector>
#include <string>
#include <sstream>
#include <iomanip>

using namespace std;

// Function to convert dates into YYYY-MM-DD format
string standardizeDate(string date)
{
    int day = 0, month = 0, year = 0;
    string monthName;

    // USA or England format using "/"
    if (date.find('/') != string::npos)
    {
        stringstream ss(date);
        char slash;

        int first, second;

        ss >> first >> slash >> second >> slash >> year;

        // Detect if DD/MM/YYYY or MM/DD/YYYY
        if (first > 12)
        {
            day = first;
            month = second;
        }
        else
        {
            month = first;
            day = second;
        }
    }

    // Japan format YYYY.MM.DD
    else if (date.find('.') != string::npos)
    {
        stringstream ss(date);
        char dot;

        ss >> year >> dot >> month >> dot >> day;
    }

    // India format DD-MM-YYYY
    else if (date.find('-') != string::npos)
    {
        stringstream ss(date);
        char dash;

        ss >> day >> dash >> month >> dash >> year;
    }

    // Canada format: June 18, 2025
    else
    {
        string months[] = {
            "January", "February", "March", "April",
            "May", "June", "July", "August",
            "September", "October", "November", "December"
        };

        char comma;

        stringstream ss(date);

        ss >> monthName >> day >> comma >> year;

        // Convert month name to number
        int i;
        for (i = 0; i < 12; i++)
        {
            if (months[i] == monthName)
            {
                month = i + 1;
                break;
            }
        }
    }

    // Output in YYYY-MM-DD format
    stringstream output;

    output << year << "-";

    if (month < 10)
        output << "0";

    output << month << "-";

    if (day < 10)
        output << "0";

    output << day;

    return output.str();
}

int main()
{
    vector<string> dates;

    dates.push_back("06/18/2025");
    dates.push_back("18/06/2025");
    dates.push_back("2025.06.18");
    dates.push_back("18-06-2025");
    dates.push_back("June 18, 2025");

    cout << "Original Dates and Standardized Dates\n";
    cout << "=====================================\n\n";

    int i;

    for (i = 0; i < dates.size(); i++)
    {
        cout << "Original: " << dates[i] << endl;
        cout << "Converted: " << standardizeDate(dates[i]) << endl;
        cout << endl;
    }

    return 0;
}
