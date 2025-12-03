<?php
header('Content-Type: application/json');

// DB bağlantısı
$host = "localhost";
$dbname = "mywebsite";
$user = "postgres";
$password = "sənin_parolun";

try {
    $conn = new PDO("pgsql:host=$host;dbname=$dbname", $user, $password);
    $conn->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
} catch (PDOException $e) {
    echo json_encode(["status"=>"error","message"=>"Connection failed: ".$e->getMessage()]);
    exit;
}

// Register
if(isset($_POST['action']) && $_POST['action'] === 'register') {
    if(!isset($_POST['username'], $_POST['email'], $_POST['password'])) {
        echo json_encode(["status"=>"error","message"=>"Missing fields"]);
        exit;
    }

    $username = $_POST['username'];
    $email = $_POST['email'];
    $password = password_hash($_POST['password'], PASSWORD_BCRYPT);

    try {
        $stmt = $conn->prepare("INSERT INTO users (username, email, password) VALUES (:username, :email, :password)");
        $stmt->execute([':username'=>$username, ':email'=>$email, ':password'=>$password]);
        echo json_encode(["status"=>"success","message"=>"User registered successfully"]);
    } catch (PDOException $e) {
        echo json_encode(["status"=>"error","message"=>$e->getMessage()]);
    }
    exit;
}

// Login
if(isset($_POST['action']) && $_POST['action'] === 'login') {
    if(!isset($_POST['email'], $_POST['password'])) {
        echo json_encode(["status"=>"error","message"=>"Missing fields"]);
        exit;
    }

    $email = $_POST['email'];
    $password = $_POST['password'];

    $stmt = $conn->prepare("SELECT * FROM users WHERE email = :email");
    $stmt->execute([':email'=>$email]);
    $user = $stmt->fetch(PDO::FETCH_ASSOC);

    if($user && password_verify($password, $user['password'])) {
        echo json_encode(["status"=>"success","message"=>"Login successful","user"=>$user['username']]);
    } else {
        echo json_encode(["status"=>"error","message"=>"Invalid email or password"]);
    }
    exit;
}

// Əgər heç bir action yoxdursa
echo json_encode(["status"=>"error","message"=>"No action specified"]);
?>
