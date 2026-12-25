# Design pattern catalog

> 190 patterns from [java-design-patterns](https://github.com/iluwatar/java-design-patterns) by Ilkka Seppälä and contributors, commit 4cabb20, MIT licensed (full notice at the end). Changes: reduced to each pattern's name and plain-words summary, grouped by category.
>
> A dictionary, not a menu. Search it by name or problem. Never browse it for something to use. Most of these are class-level and belong to the build, not the architecture.

## Architectural

- **[Backends For Frontends](https://github.com/iluwatar/java-design-patterns/tree/master/backends-for-frontends)**: Give every kind of client its own tailor-made backend, instead of forcing all clients through one one-size-fits-all API.
- **[Bloc](https://github.com/iluwatar/java-design-patterns/tree/master/bloc)**: The Bloc pattern manages a single state object and dynamically notifies registered listeners whenever the state changes.
- **[Clean Architecture](https://github.com/iluwatar/java-design-patterns/tree/master/clean-architecture)**: Clean Architecture is a software design approach that isolates the core business logic from external concerns (like databases, frameworks, or UI) through strict layering and clear boundaries, ensuring that changes in one layer don't ripple through the entire system.
- **[Command Query Responsibility Segregation (CQRS)](https://github.com/iluwatar/java-design-patterns/tree/master/command-query-responsibility-segregation)**: The CQRS design pattern separates the actions of modifying data (commands) from the actions of retrieving data (queries) to enhance performance, scalability, and maintainability in software systems. By implementing CQRS, you can optimize your system's read and write operations independently, allowing for more efficient data handling and improved overall system performance.
- **[Event Sourcing](https://github.com/iluwatar/java-design-patterns/tree/master/event-sourcing)**: Event Sourcing records all state changes as a sequence of immutable events to ensure reliable state reconstruction and auditability.
- **[Event-Driven Architecture](https://github.com/iluwatar/java-design-patterns/tree/master/event-driven-architecture)**: Event-Driven Architecture is a design pattern where system behavior is dictated by the occurrence of specific events, allowing for dynamic, efficient, and decoupled responses.
- **[Flux](https://github.com/iluwatar/java-design-patterns/tree/master/flux)**: The Flux design pattern manages data flow in applications through a unidirectional architecture, coordinating actions, dispatchers, stores, and views to ensure stable and predictable state management. This pattern is particularly useful in Java design patterns for developing responsive client-side web applications.
- **[Front Controller](https://github.com/iluwatar/java-design-patterns/tree/master/front-controller)**: The Front Controller design pattern centralizes incoming web requests into a single handling point, allowing consistent processing and delegation across an application.
- **[Hexagonal Architecture](https://github.com/iluwatar/java-design-patterns/tree/master/hexagonal-architecture)**: Hexagonal Architecture organizes an application into a central core of business logic surrounded by ports and adapters that manage interactions with external systems like user interfaces and databases, allowing the core to remain independent of external concerns.
- **[Intercepting Filter](https://github.com/iluwatar/java-design-patterns/tree/master/intercepting-filter)**: The Intercepting Filter design pattern allows you to define processing steps (filters) that execute sequentially to handle and modify web requests and responses before they reach the application or are sent to the client.
- **[Layered Architecture](https://github.com/iluwatar/java-design-patterns/tree/master/layered-architecture)**: The Layered Architecture pattern organizes software into hierarchical groups of tasks, each encapsulated in distinct layers that interact with each other, facilitating ease of maintenance, scalability, and clear separation of concerns.
- **[Microservices Aggregator](https://github.com/iluwatar/java-design-patterns/tree/master/microservices-aggregrator)**: Microservices Aggregator collects pieces of data from various microservices and returns an aggregate for processing.
- **[Microservices Client-Side UI Composition](https://github.com/iluwatar/java-design-patterns/tree/master/microservices-client-side-ui-composition)**: The Client-Side UI Composition pattern breaks down the user interface into smaller, independent parts that can be developed, maintained, and scaled separately by different teams.
- **[Microservices Distributed Tracing](https://github.com/iluwatar/java-design-patterns/tree/master/microservices-distributed-tracing)**: Distributed tracing allows you to follow a request's journey through all the services it interacts with, providing insights into system performance and aiding in debugging.
- **[Model-View-Controller (MVC)](https://github.com/iluwatar/java-design-patterns/tree/master/model-view-controller)**: MVC separates the business logic from user interface by mediating Controller between Model & View.
- **[Model-View-Intent (MVI)](https://github.com/iluwatar/java-design-patterns/tree/master/model-view-intent)**: The Model-View-Intent (MVI) pattern is a reactive architectural approach where user actions (Intent) modify the application state (Model), and the updated state is then reflected back in the user interface (View) in a unidirectional and cyclical data flow.
- **[Model-View-Presenter (MVP)](https://github.com/iluwatar/java-design-patterns/tree/master/model-view-presenter)**: The Model-View-Presenter (MVP) pattern separates the user interface, business logic, and data interaction in an application, with the presenter mediating between the view and the model to facilitate clear communication and updates. Java developers use MVP to improve application structure.
- **[Model-View-ViewModel](https://github.com/iluwatar/java-design-patterns/tree/master/model-view-viewmodel)**: The MVVM design pattern separates an application into three distinct components: the Model, which holds the data and business logic; the View, which displays the user interface; and the ViewModel, which acts as an intermediary to bind data from the Model to the View.
- **[Monolithic Architecture](https://github.com/iluwatar/java-design-patterns/tree/master/monolithic-architecture)**: The monolithic design pattern structures an application as a single unified unit, where all components are tightly coupled and run within a single process.
- **[Naked Objects](https://github.com/iluwatar/java-design-patterns/tree/master/naked-objects)**: The Naked Objects design pattern automatically generates a user interface from domain objects, allowing for rapid development and easy maintenance by ensuring the UI directly reflects the underlying business model.
- **[Onion Architecture](https://github.com/iluwatar/java-design-patterns/tree/master/onion-architecture)**: The project keeps business logic in the center and treats frameworks as replaceable details around it.
- **[Page Controller](https://github.com/iluwatar/java-design-patterns/tree/master/page-controller)**: The Page Controller pattern handles requests for specific pages or actions within a Java web application, processing input, executing business logic, and determining the appropriate view for rendering the response, enhancing response handling and system architecture.
- **[Polling Pub/Sub](https://github.com/iluwatar/java-design-patterns/tree/master/polling-publisher)**: The Polling Publisher-Subscriber pattern decouples data producers from consumers by enabling asynchronous, message-driven communication. A service polls a data source and publishes messages to a message broker (e.g., Kafka), which are then consumed by one or more subscriber services.
- **[Presentation Model](https://github.com/iluwatar/java-design-patterns/tree/master/presentation-model)**: The Presentation Model design pattern separates the UI logic from the business logic by creating an intermediate model that represents the data and behavior of the UI independently, enhancing testability, maintainability, and flexibility.
- **[Service Layer](https://github.com/iluwatar/java-design-patterns/tree/master/service-layer)**: A pattern that encapsulates business logic into a distinct layer to promote separation of concerns and provide a clear API for the presentation layer.
- **[Service to Worker](https://github.com/iluwatar/java-design-patterns/tree/master/service-to-worker)**: Separates the processing logic from the view in web applications to improve maintainability and scalability.
- **[Transactional Outbox](https://github.com/iluwatar/java-design-patterns/tree/master/transactional-outbox)**: The Transactional Outbox pattern reliably publishes events in microservices architectures without requiring distributed transactions (XA/2PC). By persisting business data and event notifications in the same database transaction, it guarantees that message publishing always stays consistent with database changes.
- **[View Helper](https://github.com/iluwatar/java-design-patterns/tree/master/view-helper)**: The View Helper Design Pattern separates presentation logic from the view by delegating complex UI tasks — like formatting or conditional display — to reusable helper components. This keeps views clean, promotes reuse, and aligns with the MVC principle of separating concerns between the view and the business logic.

## Behavioral

- **[Acyclic Visitor](https://github.com/iluwatar/java-design-patterns/tree/master/acyclic-visitor)**: Acyclic Visitor allows functions to be added to existing class hierarchies without modifying the hierarchies.
- **[Bytecode](https://github.com/iluwatar/java-design-patterns/tree/master/bytecode)**: Bytecode pattern enables behavior driven by data instead of code.
- **[Chain of Responsibility](https://github.com/iluwatar/java-design-patterns/tree/master/chain-of-responsibility)**: It helps to build a chain of objects. A request enters from one end and keeps going from an object to another until it finds a suitable handler.
- **[Client Session](https://github.com/iluwatar/java-design-patterns/tree/master/client-session)**: The Client Session pattern manages user-specific data across multiple requests within a web application to maintain continuity and personalization.
- **[Collecting Parameter](https://github.com/iluwatar/java-design-patterns/tree/master/collecting-parameter)**: The Collecting Parameter pattern simplifies method calls by encapsulating multiple parameters into a single object.
- **[Command](https://github.com/iluwatar/java-design-patterns/tree/master/command)**: Storing requests as command objects allows performing an action or undoing it at a later time.
- **[Commander](https://github.com/iluwatar/java-design-patterns/tree/master/commander)**: The Commander pattern turns a request into a stand-alone object, allowing for the parameterization of commands, queueing of actions, and the implementation of undo operations.
- **[Context Object](https://github.com/iluwatar/java-design-patterns/tree/master/context-object)**: Create an object to store and manage context data, and pass this context object wherever needed in the Java application, ensuring decoupled and cleaner code.
- **[Data Mapper](https://github.com/iluwatar/java-design-patterns/tree/master/data-mapper)**: A layer of mappers that moves data between objects and a database while keeping them independent of each other.
- **[Delegation](https://github.com/iluwatar/java-design-patterns/tree/master/delegation)**: Delegation is a design pattern where an object passes on a task to a helper object.
- **[Dirty Flag](https://github.com/iluwatar/java-design-patterns/tree/master/dirty-flag)**: The Dirty Flag design pattern minimizes unnecessary operations by using a flag to track when an object's state has changed and an update is needed.
- **[Double Buffer](https://github.com/iluwatar/java-design-patterns/tree/master/double-buffer)**: It ensures a state that is being rendered correctly while that state is modifying incrementally. It is widely used in computer graphics.
- **[Double Dispatch](https://github.com/iluwatar/java-design-patterns/tree/master/double-dispatch)**: The Double Dispatch design pattern in Java allows a program to select a different function to execute based on the types of two objects involved in a call, enhancing flexibility in handling interactions between them.
- **[Execute Around](https://github.com/iluwatar/java-design-patterns/tree/master/execute-around)**: Execute Around idiom handles boilerplate code before and after business method.
- **[Feature Toggle](https://github.com/iluwatar/java-design-patterns/tree/master/feature-toggle)**: The Feature Toggle design pattern in Java allows developers to introduce new features gradually instead of deploying them all at once, facilitating better dynamic feature management.
- **[Filterer](https://github.com/iluwatar/java-design-patterns/tree/master/filterer)**: Filterer pattern is a design pattern that helps container-like objects return filtered versions of themselves.
- **[Fluent Interface](https://github.com/iluwatar/java-design-patterns/tree/master/fluent-interface)**: Fluent Interface pattern provides easily readable flowing interface to code.
- **[Game Loop](https://github.com/iluwatar/java-design-patterns/tree/master/game-loop)**: Game Loop pattern ensures that game time progresses in equal speed in all different hardware setups.
- **[Health Check](https://github.com/iluwatar/java-design-patterns/tree/master/health-check)**: The Health Check Pattern is like a regular doctor's visit for services in a microservices architecture. It helps in early detection of issues and ensures that services are healthy and available.
- **[Identity Map](https://github.com/iluwatar/java-design-patterns/tree/master/identity-map)**: The Identity Map design pattern ensures that each unique object is loaded only once and reused from a central registry, preventing duplicate objects in an application's memory.
- **[Interpreter](https://github.com/iluwatar/java-design-patterns/tree/master/interpreter)**: The Interpreter design pattern defines a representation for a language's grammar along with an interpreter that uses the representation to interpret sentences in the language.
- **[Iterator](https://github.com/iluwatar/java-design-patterns/tree/master/iterator)**: The Java Iterator Design Pattern provides a method to sequentially access elements of a collection without exposing its underlying structure. This pattern is widely used in Java programming for efficient data access.
- **[Mediator](https://github.com/iluwatar/java-design-patterns/tree/master/mediator)**: Mediator decouples a set of classes by forcing their communications flow through a mediating object.
- **[Memento](https://github.com/iluwatar/java-design-patterns/tree/master/memento)**: Memento pattern captures object internal state making it easy to store and restore objects in any point of time.
- **[Mute Idiom](https://github.com/iluwatar/java-design-patterns/tree/master/mute-idiom)**: The Mute Idiom design pattern suppresses the handling of trivial or non-critical exceptions to simplify code.
- **[Notification](https://github.com/iluwatar/java-design-patterns/tree/master/notification)**: The Notification design pattern enables an object to automatically notify a list of interested observers about changes or events without knowing the specifics of the subscribers.
- **[Null Object](https://github.com/iluwatar/java-design-patterns/tree/master/null-object)**: Null Object pattern handles "empty" objects gracefully.
- **[Observer](https://github.com/iluwatar/java-design-patterns/tree/master/observer)**: Implement the Observer interface to actively monitor and respond to state changes in Java applications, improving event-driven programming efficiency.
- **[Partial Response](https://github.com/iluwatar/java-design-patterns/tree/master/partial-response)**: The Partial Response design pattern allows a system to send portions of data to the client as they become available, enabling the client to start processing the data before the complete response is received.
- **[Pipeline](https://github.com/iluwatar/java-design-patterns/tree/master/pipeline)**: Pipeline pattern is an assembly line where partial results are passed from one stage to another.
- **[Property](https://github.com/iluwatar/java-design-patterns/tree/master/property)**: Define and manage a dynamic set of properties for an object, allowing customization without altering its structure.
- **[Rate Limiting](https://github.com/iluwatar/java-design-patterns/tree/master/rate-limiting-pattern)**: To regulate the number of requests sent to a service in a specific time window, avoiding resource exhaustion and ensuring system stability. This is especially useful in distributed and cloud-native architectures.
- **[Rule Engine](https://github.com/iluwatar/java-design-patterns/tree/master/rule-engine)**: The Rule Engine pattern turns each branch of a giant `if/else` into its own object and hands a collection of them to an engine that runs them all against the same input, collecting which passed and which failed.
- **[Specification](https://github.com/iluwatar/java-design-patterns/tree/master/specification)**: The Specification design pattern in Java enables the efficient encapsulation and reuse of business rules, offering a flexible and dynamic way to combine criteria for robust software development
- **[State](https://github.com/iluwatar/java-design-patterns/tree/master/state)**: State pattern allows an object to change its behavior.
- **[Strategy](https://github.com/iluwatar/java-design-patterns/tree/master/strategy)**: Strategy pattern allows choosing the best-suited algorithm at runtime.
- **[Subclass Sandbox](https://github.com/iluwatar/java-design-patterns/tree/master/subclass-sandbox)**: The Subclass Sandbox pattern allows subclasses to customize specific behaviors within a predefined algorithm structure provided by the superclass.
- **[Template Method](https://github.com/iluwatar/java-design-patterns/tree/master/template-method)**: The Java Template Method pattern outlines the core steps in the parent class, allowing child classes to tailor detailed implementations, enhancing code reusability and design flexibility in Java programming.
- **[Template View](https://github.com/iluwatar/java-design-patterns/tree/master/templateview)**: The Template View pattern provides a way to define a consistent layout in a base class while letting subclasses implement the specific, dynamic content for different views.
- **[Update Method](https://github.com/iluwatar/java-design-patterns/tree/master/update-method)**: The Update Method design pattern processes system object behavior one frame at a time
- **[Visitor](https://github.com/iluwatar/java-design-patterns/tree/master/visitor)**: The Java Visitor pattern defines operations that can be performed on nodes of various data structures, enhancing Java application extensibility.

## Concurrency

- **[Active Object](https://github.com/iluwatar/java-design-patterns/tree/master/active-object)**: The Active Object pattern decouples method execution from method invocation to improve concurrency and responsiveness in multithreaded applications.
- **[Actor Model](https://github.com/iluwatar/java-design-patterns/tree/master/actor-model)**: The Actor Model pattern enables the construction of highly concurrent, distributed, and fault-tolerant systems by using isolated components (actors) that interact exclusively through asynchronous message passing.
- **[Async Method Invocation](https://github.com/iluwatar/java-design-patterns/tree/master/async-method-invocation)**: Asynchronous method invocation starts task processing and returns immediately before the task is ready. The results of the task processing are returned to the caller later.
- **[Backpressure](https://github.com/iluwatar/java-design-patterns/tree/master/backpressure)**: The Backpressure design pattern is a flow control mechanism that prevents overwhelming a system by regulating data production based on the consumer’s processing capacity.
- **[Balking](https://github.com/iluwatar/java-design-patterns/tree/master/balking)**: Using the balking pattern, a certain code executes only if the object is in particular state.
- **[Double-Checked Locking](https://github.com/iluwatar/java-design-patterns/tree/master/double-checked-locking)**: The Double-Checked Locking pattern in software minimizes costly locking operations by first checking the lock status in a low-cost manner before proceeding with a more resource-intensive lock, ensuring efficiency and thread safety during object initialization.
- **[Event Queue](https://github.com/iluwatar/java-design-patterns/tree/master/event-queue)**: The buffer between sender and receiver improves maintainability and scalability of a system. Event queues are typically used to organize and carry out interprocess communication (IPC).
- **[Event-Based Asynchronous](https://github.com/iluwatar/java-design-patterns/tree/master/event-based-asynchronous)**: The Event-Based Asynchronous design pattern allows tasks to be executed in the background, notifying the main program via events when completed, thereby enhancing system efficiency and responsiveness without blocking ongoing operations.
- **[Fan-Out/Fan-In](https://github.com/iluwatar/java-design-patterns/tree/master/fanout-fanin)**: The Fan-Out/Fan-In pattern distributes tasks across multiple concurrent processes or threads and then aggregates the results.
- **[Fork/Join](https://github.com/iluwatar/java-design-patterns/tree/master/fork-join)**: Fork/Join splits a big problem into smaller pieces, solves each piece in parallel on separate threads, then combines all results back together.
- **[Guarded Suspension](https://github.com/iluwatar/java-design-patterns/tree/master/guarded-suspension)**: Guarded Suspension pattern is used when one thread waits for the result of another thread's execution.
- **[Half-Sync/Half-Async](https://github.com/iluwatar/java-design-patterns/tree/master/half-sync-half-async)**: The Half-Sync/Half-Async pattern separates operations into asynchronous tasks that handle events without waiting, and synchronous tasks that process these events in an orderly and blocking manner.
- **[Leader Election](https://github.com/iluwatar/java-design-patterns/tree/master/leader-election)**: The leader election pattern is a design approach that enables a distributed system to select one node as the coordinator or leader to manage tasks and maintain order, while other nodes operate as followers.
- **[Leader-Followers](https://github.com/iluwatar/java-design-patterns/tree/master/leader-followers)**: The Leader-Followers design pattern utilizes a single leader thread to distribute work among multiple follower threads, effectively managing task delegation, thread synchronization, and improving resource efficiency in concurrent programming.
- **[Lockable Object](https://github.com/iluwatar/java-design-patterns/tree/master/lockable-object)**: The Lockable Object design pattern ensures safe access to a shared resource in a multithreaded environment by allowing only one thread to access the resource at a time through locking mechanisms.
- **[Master-Worker](https://github.com/iluwatar/java-design-patterns/tree/master/master-worker)**: The Master-Worker pattern involves a master process delegating tasks to multiple worker processes, which execute them concurrently and report back, optimizing parallel task processing and throughput.
- **[Monitor](https://github.com/iluwatar/java-design-patterns/tree/master/monitor)**: Monitor pattern is used to enforce single-threaded access to data. Only one thread at a time is allowed to execute code within the monitor object.
- **[Poison Pill](https://github.com/iluwatar/java-design-patterns/tree/master/poison-pill)**: Poison Pill is a known message structure that ends the message exchange.
- **[Producer-Consumer](https://github.com/iluwatar/java-design-patterns/tree/master/producer-consumer)**: It provides a way to share data between multiple loops running at different rates.
- **[Promise](https://github.com/iluwatar/java-design-patterns/tree/master/promise)**: Promise is a placeholder for an asynchronous operation that is ongoing.
- **[Reactor](https://github.com/iluwatar/java-design-patterns/tree/master/reactor)**: The Reactor pattern efficiently handles multiple concurrent service requests by dispatching them to appropriate event handlers using a single or a limited number of threads.
- **[Thread-Pool Executor](https://github.com/iluwatar/java-design-patterns/tree/master/thread-pool-executor)**: The Thread-Pool Executor pattern maintains a pool of worker threads to execute tasks concurrently,
- **[Thread-Specific Storage](https://github.com/iluwatar/java-design-patterns/tree/master/thread-specific-storage)**: The Thread-Specific Storage pattern ensures that each thread has its own isolated instance of shared data,

## Creational

- **[Abstract Factory](https://github.com/iluwatar/java-design-patterns/tree/master/abstract-factory)**: A factory of factories; a factory that groups the individual but related/dependent factories together without specifying their concrete classes.
- **[Builder](https://github.com/iluwatar/java-design-patterns/tree/master/builder)**: Allows you to create different flavors of an object while avoiding constructor pollution. Useful when there could be several flavors of an object. Or when there are a lot of steps involved in creation of an object.
- **[Dependency Injection](https://github.com/iluwatar/java-design-patterns/tree/master/dependency-injection)**: Dependency Injection separates the creation of the client's dependencies from its own behavior.
- **[Factory](https://github.com/iluwatar/java-design-patterns/tree/master/factory)**: The Factory Design Pattern in Java is a creational pattern that defines an interface for creating an object but allows subclasses to alter the type of objects that will be created. This pattern promotes flexibility and scalability in your codebase.
- **[Factory Kit](https://github.com/iluwatar/java-design-patterns/tree/master/factory-kit)**: Factory kit is a configurable object builder, a factory to create factories.
- **[Factory Method](https://github.com/iluwatar/java-design-patterns/tree/master/factory-method)**: It provides a way to delegate the instantiation logic to child classes.
- **[Monostate](https://github.com/iluwatar/java-design-patterns/tree/master/monostate)**: Monostate allows multiple instances of a class to share the same state by channeling their state management through a common shared structure. This ensures consistent state across all instances while maintaining the facade of independent objects.
- **[Multiton](https://github.com/iluwatar/java-design-patterns/tree/master/multiton)**: The Multiton pattern is an extension of the Singleton pattern, offering a way to have a map of unique named instances instead of a single instance. This makes it a valuable Java design pattern for managing named instances efficiently.
- **[Object Pool](https://github.com/iluwatar/java-design-patterns/tree/master/object-pool)**: Object Pool manages a set of instances instead of creating and destroying them on demand.
- **[Prototype](https://github.com/iluwatar/java-design-patterns/tree/master/prototype)**: Create an object based on an existing object through cloning.
- **[Registry](https://github.com/iluwatar/java-design-patterns/tree/master/registry)**: Registry is a well-known object that other objects can use to find common objects and services.
- **[Singleton](https://github.com/iluwatar/java-design-patterns/tree/master/singleton)**: Ensures that only one object of a particular class is ever created.
- **[Step Builder](https://github.com/iluwatar/java-design-patterns/tree/master/step-builder)**: The Step Builder pattern constructs complex objects incrementally through a series of defined steps, ensuring clarity and flexibility in the creation process.
- **[Type Object](https://github.com/iluwatar/java-design-patterns/tree/master/type-object)**: Type Object pattern enables dynamic creation and management of flexible and extensible sets of related classes, ideal for Java developers seeking modularity without modifying existing codebase.

## Data access

- **[Metadata Mapping](https://github.com/iluwatar/java-design-patterns/tree/master/metadata-mapping)**: Metadata Mapping specifies the mapping between classes and tables so that we could treat a table of any database like a Java class.
- **[Optimistic Offline Lock](https://github.com/iluwatar/java-design-patterns/tree/master/optimistic-offline-lock)**: The Optimistic Offline Lock pattern manages concurrent data modifications by allowing transactions to proceed without locks, resolving conflicts only when they occur to enhance performance and scalability.
- **[Repository](https://github.com/iluwatar/java-design-patterns/tree/master/repository)**: The Repository pattern provides a central place for handling all data access logic, abstracting the complexities of data storage and retrieval from the rest of the application.
- **[Serialized LOB](https://github.com/iluwatar/java-design-patterns/tree/master/serialized-lob)**: The Serialized LOB design pattern manages the storage of large objects, such as files or multimedia, by serializing and storing them directly within a database.
- **[Sharding](https://github.com/iluwatar/java-design-patterns/tree/master/sharding)**: Separates the processing logic from the view in web applications to improve maintainability and scalability.
- **[Single Table Inheritance](https://github.com/iluwatar/java-design-patterns/tree/master/single-table-inheritance)**: Single Table Inheritance stores an entire class hierarchy in a single database table, using a type discriminator column to distinguish between different subclasses.
- **[Table Inheritance](https://github.com/iluwatar/java-design-patterns/tree/master/table-inheritance)**: The Table Inheritance pattern maps each class within an inheritance hierarchy to its own database table, storing common attributes in a base table and subclass-specific attributes in separate joined tables.
- **[Table Module](https://github.com/iluwatar/java-design-patterns/tree/master/table-module)**: The Table Module pattern centralizes and encapsulates database access logic for a specific table, simplifying data retrieval and manipulation while hiding database complexities.
- **[Transaction Script](https://github.com/iluwatar/java-design-patterns/tree/master/transaction-script)**: Transaction Script organizes business logic into transactions that the system needs to carry out.
- **[Unit of Work](https://github.com/iluwatar/java-design-patterns/tree/master/unit-of-work)**: The Unit of Work pattern tracks changes to objects during a transaction and commits all changes as a single unit to ensure consistency and efficiency.
- **[Version Number](https://github.com/iluwatar/java-design-patterns/tree/master/version-number)**: The Version Number pattern in Java provides robust protection against concurrent updates, ensuring reliable data versioning in distributed systems.
- **[Write-Ahead Log](https://github.com/iluwatar/java-design-patterns/tree/master/write-ahead-log)**: Write-Ahead Log guarantees that no state mutation is lost during sudden system crashes by writing changes to a fast append-only disk log file before updating the in-memory store.

## Functional

- **[Callback](https://github.com/iluwatar/java-design-patterns/tree/master/callback)**: Callback is a method passed to an executor which will be called at a defined moment.
- **[Collection Pipeline](https://github.com/iluwatar/java-design-patterns/tree/master/collection-pipeline)**: The Collection Pipeline pattern in Java involves processing data through a series of operations using the Stream API. Each operation transforms the data in sequence, akin to an assembly line in a factory, promoting functional programming principles.
- **[Combinator](https://github.com/iluwatar/java-design-patterns/tree/master/combinator)**: The combinator design pattern combines simple, reusable functions to create more complex and flexible operations.
- **[Currying](https://github.com/iluwatar/java-design-patterns/tree/master/currying)**: Decompose a function that take multiple arguments into multiple functions that take a single argument.
- **[Function Composition](https://github.com/iluwatar/java-design-patterns/tree/master/function-composition)**: The Function Composition pattern allows building complex functions by combining simpler ones, making it easier to manage, test, and reuse individual pieces of functionality.
- **[MapReduce](https://github.com/iluwatar/java-design-patterns/tree/master/map-reduce)**: MapReduce splits a large problem into smaller parts, processes them in parallel, and then combines the results.
- **[Monad](https://github.com/iluwatar/java-design-patterns/tree/master/monad)**: Monad pattern ensures that each operation is executed regardless of the success or failure of previous ones.
- **[Trampoline](https://github.com/iluwatar/java-design-patterns/tree/master/trampoline)**: The Trampoline pattern in Java allows efficient recursion without running out of stack memory, optimizing deep recursive calls for better performance and stack safety.

## Idiom

- **[Immutable](https://github.com/iluwatar/java-design-patterns/tree/master/immutable)**: An immutable object is one whose state is fixed at construction time and can never change. Instead of modifying an existing object, you create a new one with the desired state.

## Integration

- **[Ambassador](https://github.com/iluwatar/java-design-patterns/tree/master/ambassador)**: With the Ambassador pattern, we can implement less-frequent polling from clients along with latency checks and logging.
- **[Anti-Corruption Layer](https://github.com/iluwatar/java-design-patterns/tree/master/anti-corruption-layer)**: The Anti-Corruption Layer design pattern protects a system from the complexities and changes of external systems by providing an intermediary translation layer.
- **[Gateway](https://github.com/iluwatar/java-design-patterns/tree/master/gateway)**: Gateway can provide an interface which lets internal system to utilize external service.
- **[Microservices API Gateway](https://github.com/iluwatar/java-design-patterns/tree/master/microservices-api-gateway)**: For a system implemented using microservices architecture, API Gateway is the single entry point that aggregates the calls to the individual microservices.
- **[Microservices Log Aggregation](https://github.com/iluwatar/java-design-patterns/tree/master/microservices-log-aggregation)**: The Log Aggregation design pattern centralizes the collection and analysis of log data from multiple applications or services to simplify monitoring and troubleshooting.
- **[Microservices Messaging](https://github.com/iluwatar/java-design-patterns/tree/master/microservices-messaging)**: The Microservices Messaging pattern allows services to communicate asynchronously through a message broker, enabling them to work independently without waiting for each other.

## Messaging

- **[Data Bus](https://github.com/iluwatar/java-design-patterns/tree/master/data-bus)**: Data Bus is a design pattern that connects components of an application for communication based on the type of message or event being transferred. This pattern promotes decoupling, making it easier to scale and maintain the system by allowing components to communicate without direct dependencies.
- **[Event Aggregator](https://github.com/iluwatar/java-design-patterns/tree/master/event-aggregator)**: Event Aggregator is a design pattern that allows multiple event sources to communicate with event handlers through a central point, rather than having each event source communicate directly with each handler.
- **[Microservices Idempotent Consumer](https://github.com/iluwatar/java-design-patterns/tree/master/microservices-idempotent-consumer)**: The Idempotent Consumer pattern prevents duplicate messages from causing unintended side effects by ensuring that processing the same message multiple times results in the same outcome. This makes message processing safe in distributed systems where duplicates may occur.
- **[Publish-Subscribe](https://github.com/iluwatar/java-design-patterns/tree/master/publish-subscribe)**: The Publish-Subscribe design pattern allows senders (publishers) to broadcast messages to multiple receivers (subscribers) without knowing who they are, enabling loose coupling and asynchronous communication in a system.

## Performance optimization

- **[Caching](https://github.com/iluwatar/java-design-patterns/tree/master/caching)**: Caching pattern keeps frequently needed data in fast-access storage to improve performance.
- **[Data Locality](https://github.com/iluwatar/java-design-patterns/tree/master/data-locality)**: The Data Locality pattern organizes data in memory to reduce access times and improve performance by ensuring that data frequently accessed together is stored close together. This is crucial for high-performance applications like game engines and real-time data processing systems.
- **[Lazy Loading](https://github.com/iluwatar/java-design-patterns/tree/master/lazy-loading)**: The Lazy Loading pattern defers the creation of an object or resource until it's actually needed, optimizing memory usage and improving performance.

## Resilience

- **[Bulkhead](https://github.com/iluwatar/java-design-patterns/tree/master/microservices-bulkhead)**: Give every downstream dependency its own bounded pool of threads, so one misbehaving dependency can only exhaust its own pool.
- **[Circuit Breaker](https://github.com/iluwatar/java-design-patterns/tree/master/circuit-breaker)**: Circuit Breaker allows graceful handling of failed remote services. It's especially useful when all parts of our application are highly decoupled from each other, and failure of one component doesn't mean the other parts will stop working.
- **[Fallback](https://github.com/iluwatar/java-design-patterns/tree/master/fallback)**: Fallback ensures that if a primary service call fails, the application falls back to a backup strategy (e.g. cached response, default value, or simplified service) rather than raising an error and failing completely.
- **[Load Shedding](https://github.com/iluwatar/java-design-patterns/tree/master/microservices-load-shedding)**: When a service is at capacity, say no to new requests right away instead of letting them queue up and slow everything down. Drop the least important work first.
- **[Queue-Based Load Leveling](https://github.com/iluwatar/java-design-patterns/tree/master/queue-based-load-leveling)**: Queue-Based Load Leveling is a design pattern that uses a queue to manage and balance the workload between producers and consumers, preventing system overload and ensuring smooth processing.
- **[Retry](https://github.com/iluwatar/java-design-patterns/tree/master/retry)**: Retry pattern transparently retries failed operations over network.
- **[Saga](https://github.com/iluwatar/java-design-patterns/tree/master/saga)**: The Saga pattern in Java coordinates distributed transactions across microservices using a sequence of events and compensating actions to ensure data consistency and fault tolerance.
- **[Tolerant Reader](https://github.com/iluwatar/java-design-patterns/tree/master/tolerant-reader)**: Utilize the Tolerant Reader pattern to establish robust and resilient communication between services, ensuring data compatibility and integration.

## Resource management

- **[Resource Acquisition Is Initialization (RAII)](https://github.com/iluwatar/java-design-patterns/tree/master/resource-acquisition-is-initialization)**: The RAII pattern in Java allows for exception-safe resource management, ensuring robust handling of critical resources.
- **[Server Session](https://github.com/iluwatar/java-design-patterns/tree/master/server-session)**: The Server Session design pattern manages and stores user session data on the server to maintain state across multiple client requests in web applications.
- **[Throttling](https://github.com/iluwatar/java-design-patterns/tree/master/throttling)**: Throttling pattern is used to rate-limit access to a resource.

## Service discovery

- **[Microservices Pattern - Self-Registration](https://github.com/iluwatar/java-design-patterns/tree/master/microservices-self-registration)**: The intent of the Self-Registration pattern is to enable microservices to automatically announce their presence and location to a central registry (like Eureka) upon startup, simplifying service discovery and allowing other services to find and communicate with them without manual configuration or hardcoded addresses. This promotes dynamic and resilient microservices architectures.

## Structural

- **[Abstract Document](https://github.com/iluwatar/java-design-patterns/tree/master/abstract-document)**: Abstract Document pattern allows attaching properties to objects without them knowing about it.
- **[Adapter](https://github.com/iluwatar/java-design-patterns/tree/master/adapter)**: Adapter pattern lets you wrap an otherwise incompatible object in an adapter to make it compatible with another class.
- **[Bridge](https://github.com/iluwatar/java-design-patterns/tree/master/bridge)**: Bridge pattern is about preferring composition to inheritance. Implementation details are pushed from a hierarchy to another object with a separate hierarchy.
- **[Business Delegate](https://github.com/iluwatar/java-design-patterns/tree/master/business-delegate)**: Business Delegate adds an abstraction layer between the presentation and business tiers.
- **[Composite](https://github.com/iluwatar/java-design-patterns/tree/master/composite)**: The Composite Design Pattern lets clients uniformly treat individual objects and compositions of objects.
- **[Composite Entity](https://github.com/iluwatar/java-design-patterns/tree/master/composite-entity)**: The Composite Entity pattern in Java allows a set of related persistent objects to be represented and managed by a unified object, simplifying enterprise application design.
- **[Composite View](https://github.com/iluwatar/java-design-patterns/tree/master/composite-view)**: Composite View Pattern is having a main view being composed of smaller subviews. The layout of this composite view is based on a template. A View-manager then decides which subviews to include in this template.
- **[Converter](https://github.com/iluwatar/java-design-patterns/tree/master/converter)**: The Converter Pattern simplifies mapping instances of one class to instances of another class, ensuring consistent and clean data transformation.
- **[Curiously Recurring Template Pattern (CRTP)](https://github.com/iluwatar/java-design-patterns/tree/master/curiously-recurring-template-pattern)**: The CRTP in Java ensures that certain methods within a type can accept arguments specific to its subtypes, enabling more efficient and type-safe polymorphic behavior at compile time.
- **[DAO Factory](https://github.com/iluwatar/java-design-patterns/tree/master/dao-factory)**: The DAO Factory pattern abstracts the creation of Data Access Objects (DAOs), allowing you to request a specific DAO from a central factory without worrying about its underlying implementation. This makes the code easier to maintain and flexible to change, especially when switching between databases or storage mechanisms.
- **[Data Access Object (DAO)](https://github.com/iluwatar/java-design-patterns/tree/master/data-access-object)**: DAO is an interface we provide over the base persistence mechanism.
- **[Data Transfer Object (DTO)](https://github.com/iluwatar/java-design-patterns/tree/master/data-transfer-object)**: Using DTO, relevant information can be fetched with a single backend query.
- **[Decorator](https://github.com/iluwatar/java-design-patterns/tree/master/decorator)**: Decorator pattern lets you dynamically change the behavior of an object at run time by wrapping them in an object of a decorator class.
- **[Domain Model](https://github.com/iluwatar/java-design-patterns/tree/master/domain-model)**: The Domain Model is an object model of the domain that incorporates both behavior and data.
- **[Dynamic Proxy](https://github.com/iluwatar/java-design-patterns/tree/master/dynamic-proxy)**: The Dynamic Proxy Pattern in Java is a specialized form of proxy, serving as a flexible and dynamic method to intercept and manipulate method calls. By utilizing dynamic proxies, developers can implement additional functionalities without modifying the original class code. This is particularly useful in scenarios requiring enhancement of existing functionalities.
- **[Extension Objects](https://github.com/iluwatar/java-design-patterns/tree/master/extension-objects)**: The Extension Objects pattern is used to dynamically add functionality to objects without modifying their core classes. It is a behavioural design pattern used for adding new functionality to existing classes and objects within a program. This pattern provides programmers with the ability to extend/modify class functionality without having to refactor existing source code.
- **[Facade](https://github.com/iluwatar/java-design-patterns/tree/master/facade)**: Facade pattern provides a simplified interface to a complex subsystem.
- **[Flyweight](https://github.com/iluwatar/java-design-patterns/tree/master/flyweight)**: It is used to minimize memory usage or computational expenses by sharing as much as possible with similar objects.
- **[Marker Interface](https://github.com/iluwatar/java-design-patterns/tree/master/marker-interface)**: The Marker Interface design pattern in Java uses empty interfaces to signal or define certain properties and behaviors of objects in a type-safe way, without requiring specific method implementations.
- **[Money](https://github.com/iluwatar/java-design-patterns/tree/master/money)**: The Money pattern encapsulates both an amount and its currency, ensuring financial operations are precise, consistent, and maintainable.
- **[Parameter Object](https://github.com/iluwatar/java-design-patterns/tree/master/parameter-object)**: The Parameter Object pattern encapsulates multiple related parameters into a single object to simplify method signatures and enhance code maintainability.
- **[Private Class Data](https://github.com/iluwatar/java-design-patterns/tree/master/private-class-data)**: Private class data pattern prevents manipulation of data that is meant to be immutable by separating the data from the methods that use it into a class that maintains the data state.
- **[Proxy](https://github.com/iluwatar/java-design-patterns/tree/master/proxy)**: Utilizing the Java Proxy pattern, a class encapsulates the functionality of another, streamlining access control and operation efficiency.
- **[Role Object](https://github.com/iluwatar/java-design-patterns/tree/master/role-object)**: The Role Object pattern in Java models context-specific views through separate, dynamically managed role objects, enhancing modular design and runtime adaptability.
- **[Separated Interface](https://github.com/iluwatar/java-design-patterns/tree/master/separated-interface)**: Defines a client interface separate from its implementation to allow for flexible and interchangeable components.
- **[Servant](https://github.com/iluwatar/java-design-patterns/tree/master/servant)**: The Java Servant pattern effectively centralizes common functionality for multiple classes, enabling decoupled and reusable operations in software development without altering the original classes, promoting efficient Java design practices.
- **[Service Locator](https://github.com/iluwatar/java-design-patterns/tree/master/service-locator)**: The Service Locator pattern centralizes the logic for locating services, thereby decoupling clients from the concrete implementations of these services.
- **[Session Facade](https://github.com/iluwatar/java-design-patterns/tree/master/session-facade)**: Session Facade provides a simplified interface to complex business logic in Java applications, reducing client complexity and minimizing network overhead by encapsulating interactions within a single session component.
- **[Spatial Partition](https://github.com/iluwatar/java-design-patterns/tree/master/spatial-partition)**: The Spatial Partition design pattern organizes objects in a defined space to optimize spatial queries and operations.
- **[Special Case](https://github.com/iluwatar/java-design-patterns/tree/master/special-case)**: The Special Case design pattern encapsulates and isolates exceptional conditions and specific scenarios to simplify the main code logic and enhance maintainability.
- **[Strangler](https://github.com/iluwatar/java-design-patterns/tree/master/strangler)**: The Strangler Design Pattern incrementally replaces a legacy system by developing a new system alongside it and gradually migrating functionality until the old system is entirely replaced.
- **[Twin](https://github.com/iluwatar/java-design-patterns/tree/master/twin)**: It provides a way to form two closely coupled subclasses that can act as a twin class having two ends.
- **[Value Object](https://github.com/iluwatar/java-design-patterns/tree/master/value-object)**: Value objects are equal when their attributes have the same value.
- **[Virtual Proxy](https://github.com/iluwatar/java-design-patterns/tree/master/virtual-proxy)**: The virtual proxy pattern allows a representative class to stand in for another class to control access to it, particularly for resource-intensive operations.

## Testing

- **[Arrange/Act/Assert](https://github.com/iluwatar/java-design-patterns/tree/master/arrange-act-assert)**: Arrange/Act/Assert is a testing pattern that organizes tests into three clear steps for easy maintenance.
- **[Object Mother](https://github.com/iluwatar/java-design-patterns/tree/master/object-mother)**: The Object Mother Pattern is a design pattern used in Java to simplify the creation of objects with specific configurations, especially for testing. Instead of manually constructing objects with varying properties for each test case, you create a dedicated "Object Mother" class or method that produces these objects with predefined settings. This ensures that you have consistent and predictable test data, making your tests more reliable and easier to manage.
- **[Page Object](https://github.com/iluwatar/java-design-patterns/tree/master/page-object)**: The Page Object design pattern creates an abstraction layer for web pages, encapsulating their elements and interactions to simplify and maintain automated UI testing scripts.
- **[Service Stub](https://github.com/iluwatar/java-design-patterns/tree/master/service-stub)**: Use a fake service to return predictable results without relying on external systems.

## License notice

```
The MIT License (MIT)

Copyright © 2014-2024 Ilkka Seppälä

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

Module Model-view-viewmodel is using ZK framework
ZK framework is licensed under LGPL and the license can be found at lgpl-3.0.txt
```
