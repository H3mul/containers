#Spec: {
    app:  #NonEmptyString
    version: #NonEmptyString
    base?: #NonEmptyString // git URL of an image to build first; the Dockerfile uses it as `FROM base`
    builds: [...#Build]
    image?: #Image
}

#Image: {
    registry?: #Registry
}

#Registry: "ghcr.io" | "docker.io"

#Build: {
    name: #NonEmptyString
    platforms: [...#AcceptedPlatforms]
    args?: [string]: string
}
#AcceptedPlatforms: "linux/amd64" | "linux/arm64"

#NonEmptyString: string & !=""
