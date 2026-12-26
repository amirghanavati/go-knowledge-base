---
title: Packages
---

As a Go project grows, packages help divide its code into smaller groups. This chapter introduces package imports, dependencies, and ways to handle import names.

## What you'll learn

- How packages organize code and how to import standard and third-party packages.
- How Go Modules store and select dependencies.
- How to use import aliases and blank imports.
- How to create a package and use exported names.
- How to initialize a module and manage requirements with `go mod tidy`.
- How to inspect and maintain dependencies with other `go mod` commands.
- How to format Go files with `go fmt` and `gofmt`.

## What is a package?

A package groups related Go source files in a directory. It helps organize code and lets other packages reuse exported names. Each Go source file begins with a package declaration, including files in the executable's `main` package.

```go
package main
```

## Import packages

An `import` declaration makes another package available in a file. The string in the declaration is the **import path**. You can write separate declarations or group them in parentheses.

```go
import "fmt"
import "strings"
```

The grouped form is common when a file uses several packages.

```go
import (
	"fmt"
	"strings"
	"time"
)
```

Use the package name to refer to an exported member, such as `strings.ToUpper`. An imported package must be used in the file unless you import it with the blank identifier.

## Standard and third-party packages

The standard library comes with Go. Its packages include the following.

| Package | Use |
| --- | --- |
| `fmt` | Formatted input and output |
| `os` | Operating system functions |
| `strings` | Text operations |

Some standard library paths contain slashes, as in `math/rand` and `net/http`. The package name is usually the last part of the path, such as `http`. The package declaration determines its name.

Third-party packages come from other modules. Their paths often start with the domain where the module is hosted. For example, the `assert` package in Testify can be imported as follows.

```go
import "github.com/stretchr/testify/assert"
```

## Create a local package

Put related code in a directory of its own. Go normally compiles the source files in a directory as one package. For example, a project with arithmetic operations can use this layout.

```text
myproject/
├── go.mod
├── main.go
└── mathops/
    └── sum.go
```

Declare the package at the start of `mathops/sum.go`. Other files in that directory normally use the same package name.

```go
package mathops

func Add(a, b int) int {
	return a + b
}

func secretCalculation(n int) int {
	return n * 2
}
```

Use short, descriptive names in lowercase, usually matching the directory name. Avoid underscores and camelCase in package names. For example, use `myutils` instead of `my_utils`.

### Exported and unexported names

A package-level name beginning with an uppercase Unicode letter is exported and can be used by other packages. `Add` is exported. The unexported `secretCalculation` is available within `mathops`. The same rule applies to types, variables, constants, and struct fields.

If `go.mod` declares `module myproject`, import the local package from `main.go` using `myproject/mathops`.

```go
package main

import (
	"fmt"
	"myproject/mathops"
)

func main() {
	result := mathops.Add(10, 20)
	fmt.Println("Result:", result)
	// mathops.secretCalculation(5) // not exported
}
```

Uncommenting the last call causes a compile error because `secretCalculation` is unexported.

## Modules and dependencies

A module contains packages that are versioned and distributed together. Its root contains `go.mod`, which records the module path, the required Go version, and dependency requirements. For a published project, the module path usually matches the repository path.

To initialize the example module, run the following in the project directory.

```sh
go mod init myproject
```

An initial `go.mod` may look like this. The Go version depends on the toolchain used to initialize the module.

```text
module myproject

go 1.25.3
```

### go mod tidy

Suppose `main.go` imports a third-party package to generate a UUID.

```go
package main

import (
	"fmt"
	"github.com/pborman/uuid"
)

func main() {
	id := uuid.New()
	fmt.Println("Generated UUID:", id)
}
```

Run the following from the module root to align the requirements with the code.

```sh
go mod tidy
```

The command finds packages used by the module, downloads missing dependencies, updates `go.mod`, and removes requirements that are no longer needed. For example, `go.mod` could then contain the following entries.

```text
module myproject

go 1.25.3

require github.com/pborman/uuid v1.2.1

require github.com/google/uuid v1.0.0 // indirect
```

The module containing `pborman/uuid` is a direct dependency because the program imports it. `google/uuid` is indirect because the imported module depends on it. Selected versions may differ with the dependency graph.

`go get` lets you select or change a dependency version explicitly. For example, run the following to add Testify.

```sh
go get github.com/stretchr/testify
```

Go stores downloaded modules in a shared cache, normally `$GOPATH/pkg/mod`. Different versions can coexist there. Each project selects versions through its module settings, so a separate virtual environment is unnecessary.

### The go.sum file

Go records checksums for downloaded module files in `go.sum`. It uses them to compare module data with previously recorded values on later downloads. A mismatch causes the Go command to report an error. Keep `go.mod` and `go.sum` in version control.

## Find packages

Search [pkg.go.dev](https://pkg.go.dev/) for a topic such as database or PDF. Package pages provide documentation for exported names and often include usage examples.

## Import aliases

An import can have a local name. This is useful when two packages declare the same name or when a shorter name makes the code clearer.

```go
package main

import (
	"fmt"
	htmltmpl "html/template"
	texttmpl "text/template"
)

func main() {
	fmt.Println(htmltmpl.New("page").Name())
	fmt.Println(texttmpl.New("message").Name())
}
```

Both packages are named `template`. The aliases distinguish them within this file.

## Blank imports

Go reports an error for an unused import. Sometimes a package is imported only for its initialization, such as registering a database driver. Put the blank identifier `_` before the import path in that case.

```go
import (
	"database/sql"
	_ "github.com/lib/pq"
)
```

The blank import runs the driver's initialization. Code can then use `database/sql` with the registered driver. The file must still use `database/sql` directly.

## Go module commands

The `go mod` commands help manage a module throughout development. Run them from the module directory.

### Initialize and tidy

`go mod init` creates `go.mod`. Specify the module path explicitly so it matches the intended location of the project.

```sh
go mod init example.com/myproject
go mod tidy
```

`go mod tidy` adds missing requirements, removes ones no longer needed, and updates `go.sum` as needed.

### Download dependencies

`go run` and `go build` can download dependencies when needed. To populate the module cache ahead of a build, run the following command.

```sh
go mod download
```

This is useful in Docker builds and CI pipelines, where dependency downloads can be cached before compiling the application.

### Verify the module cache

`go mod verify` checks cached module archives and extracted files against hashes recorded when they were downloaded. It reports changes to cached modules.

```sh
go mod verify
```

If the cached modules are unchanged, the command prints the following.

```text
all modules verified
```

### Explain a dependency

`go mod why` shows a shortest import path to a package. With `-m`, it accepts a module path and shows a path to a package in that module.

```sh
go mod why -m golang.org/x/text
```

An illustrative output could look like this.

```text
# golang.org/x/text
myproject
example.com/lib
golang.org/x/text/language
```

Here, the main module imports `example.com/lib`, which imports a package from `golang.org/x/text`.

### View the module graph

`go mod graph` prints module requirements. Each line contains a module and one of its dependency requirements. Versioned modules use the form `path@version`.

```sh
go mod graph
```

For example, the output might contain these edges.

```text
myproject example.com/dependency@v1.2.0
example.com/dependency@v1.2.0 example.com/sub-dependency@v0.5.0
```

The text can also be used as input for tools that visualize the graph.

## Vendor and edit modules

### Copy dependencies into the project

`go mod vendor` copies the packages needed to build and test the main module into a `vendor` directory. The directory can be committed to version control when a project needs local copies for offline builds.

```sh
go mod vendor
```

Running the command again rebuilds the directory. Keep changes to dependencies outside the generated `vendor` directory.

### Edit go.mod

`go mod edit` changes `go.mod` from the command line. It is useful in scripts. The following commands format the file, change its Go version directive, and replace a module with a local directory, respectively.

```sh
go mod edit -fmt
go mod edit -go=1.25
go mod edit -replace example.com/original=./my-fork
```

The replacement directory must contain a module. Changing the Go directive records the required version in `go.mod`.

## Format Go code

Go provides a standard format for source code. The `gofmt` tool applies it to spacing, indentation, and other layout details.

### Format with go fmt

Suppose `main.go` has uneven spacing and indentation.

```go
package main
import(
"fmt"
)
func main() {
    var word string
       word="Hello, Go!"
fmt.Println("Message:",word)
}
```

Run the following command to format the file in place.

```sh
go fmt main.go
```

The file then looks like this.

```go
package main

import (
	"fmt"
)

func main() {
	var word string
	word = "Hello, Go!"
	fmt.Println("Message:", word)
}
```

To format packages in the current directory and its subdirectories, use `go fmt ./...`.

### Use gofmt directly

`gofmt` prints formatted code to standard output by default. The options below let you write the result or inspect the changes.

| Command | Result |
| --- | --- |
| `gofmt main.go` | Print formatted code without changing the file. |
| `gofmt -w main.go` | Write the formatted code back to the file. |
| `gofmt -d main.go` | Print a diff showing the proposed changes. |

To save a formatted copy without changing the original, redirect the output to another file.

```sh
gofmt main.go > formatted_main.go.txt
```

The `.txt` extension keeps the copy out of the package's Go source files.

### Format in the editor

[`gopls`](https://go.dev/gopls/) is the Go team's language server. Editors that support the Language Server Protocol can use it for completion, navigation to definitions, diagnostics, and formatting. VS Code with the Go extension can use `gopls` to format on save. GoLand also provides formatting through its own editor tools.
