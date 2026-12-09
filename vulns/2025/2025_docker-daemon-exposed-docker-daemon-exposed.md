---
title: 'docker-daemon-exposed: Docker Daemon Exposed'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Docker
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/docker-daemon-exposed.yaml
biupoc_url: https://poc.biu.life/ti/YiR_FvfJmqey4mRiAnjtcd7N5WZUcnlmUl4scai4x6KuQOgNbLN4lnyzwlRuRIvcFf12Ay0JBlOX
references:
- https://medium.com/@iramjack8/container-vulnerabilities-part-2-3e3ae8c07934
- https://blog.cyberadvisors.com/technical-blog/simple-security-fails-part-3-docker-daemon
- https://www.darkreading.com/cyber-risk/exposed-docker-daemons-fuel-ddos-botnet
- https://skf.gitbook.io/asvs-write-ups/exposed-docker-daemon/exposed-docker
- https://forums.truenas.com/t/expose-docker-daemon-socket/22954
- https://www.cloudvulnerabilityscanner.com/posts/exposed-docker-daemon-ports-risks-prevention
- https://akshayborase.medium.com/remote-code-execution-via-exposed-docker-daemon-322b7ac33b1d
- https://blogs.jsmon.sh/what-is-exposed-docker-api-ways-to-exploit-examples-and-impact/
- https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html
- https://www.akamai.com/blog/security-research/new-malware-targeting-docker-apis-akamai-hunt
- https://blog.quarkslab.com/why-is-exposing-the-docker-socket-a-really-bad-idea.html
- https://blog.secureflag.com/2020/11/19/securing-the-docker-ecosystem-part-1-the-docker-daemon/
- https://docs.docker.com/engine/daemon/remote-access/
---

# docker-daemon-exposed: Docker Daemon Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YiR_FvfJmqey4mRiAnjtcd7N5WZUcnlmUl4scai4x6KuQOgNbLN4lnyzwlRuRIvcFf12Ay0JBlOX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Docker
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Docker Daemon exposed on the network map can help remote attacker to gain access to the Docker containers and potentially the host system.fofa: port="2375" && server="docker"

## PoC

```yaml
id: docker-daemon-exposed

info:
  name: Docker Daemon Exposed
  author: Arm!tage
  severity: critical
  description: |
    Docker Daemon exposed on the network map can help remote attacker to gain access to the Docker containers and potentially the host system.
  metadata:
    verified: true
    max-request: 2
    shodan-query: port:2375 product:"docker"
    fofa-query: app="docker-Daemon" && port="2375"
  tags: docker,exposure,misconfig,vuln

http:
  - raw:
      - |
        GET /version HTTP/1.1
        Host: {{Hostname}}

      - |
        GET /v{{version}}/containers/json HTTP/1.1
        Host: {{Hostname}}

    matchers:
      - type: dsl
        dsl:
          - 'status_code_2 == 200'
          - 'contains(body_1, "ApiVersion") && contains(body_1, "GitCommit") && contains(body_1, "GoVersion")  && contains(body_1, "KernelVersion")'
          - 'contains(body_2, "Id") && contains(body_2, "Names") && contains(body_2, "Image") && contains(body_2, "Command") && contains(body_2, "PrivatePort") && contains(body_2, "PublicPort") || contains(body_2, "[]")'
        condition: and

    extractors:
      - type: regex
        name: version
        group: 1
        regex:
          - '"ApiVersion":"(.*?)"'
        internal: true
# digest: 490a00463044022024b13df2e7b28154442ac2bf7ac123ea41d7aa1fe2d341745524634eb3ff216e0220716c3af7be2c2e2a24fefcb3e74d90d9432953fe92759a8a04416f986e192eba:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_docker-daemon-exposed-docker-daemon-exposed.yaml`](../../pocs/2025/2025_docker-daemon-exposed-docker-daemon-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/docker-daemon-exposed.yaml
- https://medium.com/@iramjack8/container-vulnerabilities-part-2-3e3ae8c07934
- https://blog.cyberadvisors.com/technical-blog/simple-security-fails-part-3-docker-daemon
- https://www.darkreading.com/cyber-risk/exposed-docker-daemons-fuel-ddos-botnet
- https://skf.gitbook.io/asvs-write-ups/exposed-docker-daemon/exposed-docker
- https://forums.truenas.com/t/expose-docker-daemon-socket/22954
- https://www.cloudvulnerabilityscanner.com/posts/exposed-docker-daemon-ports-risks-prevention
- https://akshayborase.medium.com/remote-code-execution-via-exposed-docker-daemon-322b7ac33b1d
- https://blogs.jsmon.sh/what-is-exposed-docker-api-ways-to-exploit-examples-and-impact/
- https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html
- https://www.akamai.com/blog/security-research/new-malware-targeting-docker-apis-akamai-hunt
- https://blog.quarkslab.com/why-is-exposing-the-docker-socket-a-really-bad-idea.html
- https://blog.secureflag.com/2020/11/19/securing-the-docker-ecosystem-part-1-the-docker-daemon/
- https://docs.docker.com/engine/daemon/remote-access/
