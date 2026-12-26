---
title: Packages
---

Packages organize Go code into reusable units. In this chapter, you'll build a small package, import it from a program, and manage its dependencies with Go Modules.

## What you'll learn

- How packages organize files and how to use the standard library.
- How modules and `go.mod` define a project and its dependencies.
- How to create a package and choose which names other packages can use.
- How to add, update, and remove unused dependencies with `go mod` commands.
- How to format Go files with `gofmt` and `go fmt`.

## Packages and imports

Every Go source file begins with a `package` declaration. Files in the same directory normally belong to the same package and can use each other's declarations. A package named `main` with a `main` function can be built as an executable. Other packages can be imported by programs and by other packages.

Go's standard library includes packages such as `fmt` for formatted output, `strings` for text operations, and `time` for working with dates and durations. Import a package by its path, then use its name to access exported members.

```go
package main

import (
	"fmt"
	"strings"
)

func main() {
	fmt.Println(strings.ToUpper("hello")) // HELLO
}
```

The standard library comes with Go, so these imports need no separate download. An imported package must be used in the file that imports it.

## Modules and go.mod

A **module** is a collection of packages versioned together. Its root directory contains `go.mod`, which declares the module path and the Go version it requires. A `require` entry records a dependency's minimum required version.

Create a directory for the example and initialize a module inside it.

```sh
mkdir hello
cd hello
go mod init example.com/hello
```

The generated `go.mod` starts with a `module` line and a `go` line. Use a module path that matches the repository location if you plan to publish it. The import path of a package is the module path followed by its directory relative to the module root.

## Create a local package

Create the following files inside the module.

```text
hello/
├── go.mod
├── main.go
└── greeting/
    └── greeting.go
```

In `greeting/greeting.go`, define a function that callers can use.

```go
package greeting

func Hello(name string) string {
	return prefix() + name
}

func prefix() string {
	return "Hello, "
}
```

Names that begin with an uppercase Unicode letter are **exported** when declared at package scope. `Hello` is available to other packages. `prefix` is unexported and can be used by files in the `greeting` package. The same naming rule applies to types, constants, variables, and struct fields that can be exported.

In `main.go`, import the package using its full path.

```go
package main

import (
	"fmt"

	"example.com/hello/greeting"
)

func main() {
	fmt.Println(greeting.Hello("Ada")) // Hello, Ada
}
```

Run `go run .` from the module root. The import path identifies the directory, and the package declaration supplies the name used in `greeting.Hello`. Keep related files together and give packages short, descriptive names.

## Manage external dependencies

An external package belongs to another module. For example, to format byte counts, add `github.com/dustin/go-humanize` from the module root.

```sh
go get github.com/dustin/go-humanize@v1.0.1
```

Replace `main.go` with the following to use the dependency.

```go
package main

import (
	"fmt"

	"github.com/dustin/go-humanize"
)

func main() {
	fmt.Println(humanize.Bytes(1000)) // 1.0 kB
}
```

Go records the required version in `go.mod` and checksums for downloaded module data in `go.sum`. Keep both files in version control.

After adding or removing imports, run `go mod tidy` to update dependency requirements and remove entries no longer needed. Use `go get` to select a version or update a dependency.

| Command | When to use it |
| --- | --- |
| `go mod init example.com/hello` | Create a module in the current directory. |
| `go get github.com/dustin/go-humanize@latest` | Select the latest available version of this dependency. |
| `go get github.com/dustin/go-humanize@v1.0.1` | Select a specific version. |
| `go mod tidy` | Align module requirements with the packages used by the module. |
| `go list -m all` | List the modules in the build list. |

Review changes to `go.mod` and `go.sum` after updating dependencies. A version update may require changes to the code that uses the dependency.

## Format Go code

Go provides a standard formatting style. By default, `gofmt` prints formatted code. Use `-w` to write the result back to a file or directory.

```sh
gofmt -w main.go greeting/greeting.go
go fmt ./...
```

`go fmt` runs `gofmt` on the packages selected by its arguments. The pattern `./...` selects packages in the current directory and its subdirectories. Formatting makes indentation and layout consistent across the project.

## Further reading

- [Go modules reference](https://go.dev/ref/mod)
- [Managing dependencies](https://go.dev/doc/modules/managing-dependencies)
- [Go standard library](https://pkg.go.dev/std)
