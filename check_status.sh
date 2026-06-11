# systemctl status $1

# if [ $? -eq 0 ]; then
#     echo "$1 is running."
# else
#     echo "$1 is down. Attempting restart..."
#     sudo systemctl restart $1 || echo "Failed with code $?."
# fi

# loop example
for SERVICE in nginx mysql redis
do
    echo "Checking status of $SERVICE..."
    systemctl status $SERVICE
done
