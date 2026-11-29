# Authorization with IAM

- Module: Developing Applications with Google Cloud: Foundations (`course_templates_874`)
- Submodule: `video_685705` (kind: `video`, order: 20)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/874/video/685705, https://www.youtube.com/watch?v=Hd7jBA4iIFU

## [page] Handling authentication and authorization - Authorization with IAM | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685705
ID: `1a0876d34920a664` | Provenance: `extracted_page`

# Handling authentication and authorization - Authorization with IAM | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685705

Previous

Mark as completed
Next

## [video_transcript] Video Hd7jBA4iIFU
Source: https://www.youtube.com/watch?v=Hd7jBA4iIFU
Time: 0.0-104.6s | https://www.youtube.com/watch?v=Hd7jBA4iIFU&t=0s
ID: `07ecd0c396ac33b5` | Provenance: `whisper_hq`

First, we review IAM authorization. IAM lets you manage access control by defining who, the principal, has what access for which resource. You can grant more granular access to Google Cloud resources by using the security principle of least privilege, which means that you should only grant access to resources that are necessary. You can specify who has access to your resources with IAM principles. A Google account represents a developer, an administrator, or any other person who interacts with Google Cloud. A service account is an account for an application or compute workload, instead of an individual end user. When you run code that's hosted on Google Cloud, the code runs as the account you specify. You can create as many service accounts as needed to represent the different logical components of your application. A Google Group is a named collection of Google accounts and service accounts. Every Google Group has a unique email address that's associated with the group. Google Groups are a convenient way to apply access controls to a collection of users. You can grant and change access controls for a whole group at once instead of one at a time for individual users or service accounts. Google Groups don't have login credentials, and you cannot use Google Groups to establish identity to make a request to access a resource. A Google Workspace account represents a virtual group of all Google accounts that it contains. Google Workspace accounts are associated with your organization's Internet domain name, such as example.com. Like Google Groups, Google Workspace accounts cannot be used to establish identity, but they enable convenient permission management. A Cloud Identity domain is like a Google Workspace account because it represents a virtual group

## [video_transcript] Video Hd7jBA4iIFU
Source: https://www.youtube.com/watch?v=Hd7jBA4iIFU
Time: 104.6-223.71s | https://www.youtube.com/watch?v=Hd7jBA4iIFU&t=104s
ID: `aa77aa4e06e0fde9` | Provenance: `whisper_hq`

of all Google accounts in an organization. however cloud identity domain users don't have access to google workspace applications and features like google workspace accounts a cloud identity domain cannot be used to establish identity google groups google workspace accounts and cloud identity domains are convenient ways to apply access policies to a collection of users you can grant access to principles for a google cloud resource some examples of resources are projects compute engine instances cloud storage buckets, or artifact registry repositories. Permissions determine what operations are allowed on a resource. In the IAM world, permissions are represented in the form of service.resource.verb. For example, pubsub.subscriptions.consume. You cannot assign a permission to a user directly. Instead, you grant the user a role. A role is a collection of permissions. When you grant a role to a user, you grant them all the permissions that the role contains. In this example, all users in the Google group named Staff are granted the Instanced Admin role on Project A. Each user would have all permissions contained in the role. IAM supports three different types of roles. Basic roles are highly permissive roles with broad access. For example, the Viewer role gets read-only access to all resources in a project. Because basic roles are so broad, they are usually not recommended for production environments. Predefined roles provide granular access to specific Google Cloud resources. Predefined roles are created and maintained by Google. An example role is run.invoker, which lets the user invoke Cloud Run services. Custom roles are user-defined and typically maintained for specific needs. You should create and use custom roles when existing predefined roles are too permissive

## [video_transcript] Video Hd7jBA4iIFU
Source: https://www.youtube.com/watch?v=Hd7jBA4iIFU
Time: 223.71-241.73s | https://www.youtube.com/watch?v=Hd7jBA4iIFU&t=223s
ID: `cd1ae622d1ccb9da` | Provenance: `whisper_hq`

for your use case. Because you have full control over the permissions given, custom roles can help enforce the principle of least privilege. The principle of least privilege says that you should provide each principle exactly the permissions necessary for it to do its job. You can grant multiple roles to the same user.

