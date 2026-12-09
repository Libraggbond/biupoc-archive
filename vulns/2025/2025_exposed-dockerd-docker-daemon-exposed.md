---
title: 'exposed-dockerd: Docker Daemon Exposed'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Docker
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/network/exposures/exposed-dockerd.yaml
biupoc_url: https://poc.biu.life/ti/YBuhZgnbcIDLHpOy_WL5axPlBTuK641kr2eSdq_03FjDdToORe8zB7dRSxfr3BuGvpMcgm5C
references:
- https://blog.cyberadvisors.com/technical-blog/simple-security-fails-part-3-docker-daemon
- https://medium.com/@iramjack8/container-vulnerabilities-part-2-3e3ae8c07934
- https://skf.gitbook.io/asvs-write-ups/exposed-docker-daemon/exposed-docker
- https://blogs.jsmon.sh/what-is-exposed-docker-api-ways-to-exploit-examples-and-impact/
- https://hacktricks.wiki/en/linux-hardening/privilege-escalation/container-security/runtime-api-and-daemon-exposure.html
- https://blog.quarkslab.com/why-is-exposing-the-docker-socket-a-really-bad-idea.html
- https://towardsaws.com/ec2-2-ways-to-expose-docker-daemon-to-the-internet-why-61e349f99744
- https://www.exploit-db.com/exploits/42356
- https://dreamlab.net/en/blog/post/abusing-dockersock-exposure/
- https://unit42.paloaltonetworks.com/tag/exposed-docker-daemon-api/
- https://www.theregister.com/2024/07/25/5yo_docker_vulnerability/
- https://xopero.com/blog/en/xanthe-malware-spreads-using-systems-with-exposed-docker-api-warning/
- https://medium.com/infosec-ninja/aws-security-incident-response-part-10-ecs-task-hijacking-through-exposed-docker-apis-8e942c67ac95
- https://medium.com/@riccardo.ancarani94/attacking-docker-exposed-api-3e01ffc3c124
---

# exposed-dockerd: Docker Daemon Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YBuhZgnbcIDLHpOy_WL5axPlBTuK641kr2eSdq_03FjDdToORe8zB7dRSxfr3BuGvpMcgm5C) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Docker
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Docker Daemon exposed on the network map can help remote attacker to gain access to the Docker containers and potentially the host system.

## PoC

```yaml
id: exposed-dockerd

info:
  name: Docker Daemon Exposed
  author: arafatansari
  severity: critical
  description: |
    Docker Daemon exposed on the network map can help remote attacker to gain access to the Docker containers and potentially the host system.
  metadata:
    verified: true
    max-request: 1
    shodan-query: port:2375 product:"docker"
  tags: network,docker,exposure,tcp,discovery
tcp:
  - inputs:
      - data: "Docker:\nVersion:\n"

    host:
      - "{{Hostname}}"
    port: 2375

    matchers:
      - type: word
        words:
          - "Server: Docker"
# digest: 490a00463044022061fd5ab7766f85ac7d69b636e92787c9e974d9845964f9ab843b4b1e3719a53f02207ba219a6c72250ac9052d089adcbf6704ca90d82e0858230122ed83155b43ad4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_exposed-dockerd-docker-daemon-exposed.yaml`](../../pocs/2025/2025_exposed-dockerd-docker-daemon-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/network/exposures/exposed-dockerd.yaml
- https://blog.cyberadvisors.com/technical-blog/simple-security-fails-part-3-docker-daemon
- https://medium.com/@iramjack8/container-vulnerabilities-part-2-3e3ae8c07934
- https://skf.gitbook.io/asvs-write-ups/exposed-docker-daemon/exposed-docker
- https://blogs.jsmon.sh/what-is-exposed-docker-api-ways-to-exploit-examples-and-impact/
- https://hacktricks.wiki/en/linux-hardening/privilege-escalation/container-security/runtime-api-and-daemon-exposure.html
- https://blog.quarkslab.com/why-is-exposing-the-docker-socket-a-really-bad-idea.html
- https://towardsaws.com/ec2-2-ways-to-expose-docker-daemon-to-the-internet-why-61e349f99744
- https://www.exploit-db.com/exploits/42356
- https://dreamlab.net/en/blog/post/abusing-dockersock-exposure/
- https://unit42.paloaltonetworks.com/tag/exposed-docker-daemon-api/
- https://www.theregister.com/2024/07/25/5yo_docker_vulnerability/
- https://xopero.com/blog/en/xanthe-malware-spreads-using-systems-with-exposed-docker-api-warning/
- https://medium.com/infosec-ninja/aws-security-incident-response-part-10-ecs-task-hijacking-through-exposed-docker-apis-8e942c67ac95
- https://medium.com/@riccardo.ancarani94/attacking-docker-exposed-api-3e01ffc3c124
