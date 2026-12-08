// Where a user will login

export default function LoginPage() {
  return (
    <div className="w-full max-w-xs">
      <h1 className="mb-4 text-center text-3xl font-semibold leading-10 tracking-tight text-black dark:text-zinc-50 ">
        Login
      </h1>
      {/* attatch inputs to variables so it can be checked */}
      {/* <form action="/" */}
      <form className="flex flex-col">
        <label htmlFor="username">Username:</label>
        <input type="text" id="username" name="username"  className="border border-gray-400 rounded px-3 py-2"/><br></br>
        <label htmlFor="password">Password:</label>
        <input type="text" id="password" name="password"  className="border border-gray-400 rounded px-3 py-2"/><br></br>
        <input type="submit" value="Login" className="mt-2 bg-white hover:bg-gray-100 text-gray-800 font-semibold py-2 px-4 border border-gray-400 rounded shadow"/>
      </form>
      
    </div>
  );
}
