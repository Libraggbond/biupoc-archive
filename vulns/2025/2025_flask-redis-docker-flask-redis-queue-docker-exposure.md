---
title: 'flask-redis-docker: Flask Redis Queue Docker - Exposure'
cve: ''
severity: 低危
type: ''
vendor: redis
product: Flask Redis Docker
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/flask-redis-docker.yaml
biupoc_url: https://poc.biu.life/ti/65UtfCXk4iPsiihvvSzHqQYzhNlFHXBa1pVlvuq6XnaPlf75fRdFuniBmy6Ag323-ZLELZ39M7VTCe5oWJp46tsm5OSi6sQ
references:
- https://github.com/fcakyon/flask-redis-docker
- https://testdriven.io/blog/asynchronous-tasks-with-flask-and-redis-queue/
- https://medium.com/@volochkov/asynchronous-tasks-with-flask-rq-and-redis-in-docker-fcc61033e1b
- https://blog.abbasmj.com/implementing-redis-task-queues-and-deploying-on-docker-compose
- https://dev.to/rahatnaqvi/how-i-built-a-flask-celery-redis-stack-with-docker-4l97
- https://medium.com/@engr.tanveersultan53/setting-up-redis-with-flask-and-docker-4e4ee42d3292
- https://nickjanetakis.com/blog/dockerize-a-flask-celery-and-redis-application-with-docker-compose
- https://oneuptime.com/blog/post/2026-03-20-portainer-flask-redis-celery/view
- https://stackoverflow.com/questions/78203700/how-do-i-connect-to-redis-in-a-container-from-a-flask-app
- https://hub.docker.com/r/rbekker87/flask-redis
---

# flask-redis-docker: Flask Redis Queue Docker - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/65UtfCXk4iPsiihvvSzHqQYzhNlFHXBa1pVlvuq6XnaPlf75fRdFuniBmy6Ag323-ZLELZ39M7VTCe5oWJp46tsm5OSi6sQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Flask Redis Docker
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Flask Redis Queue Docker is exposed.

## PoC

```yaml
id: flask-redis-docker

info:
  name: Flask Redis Queue Docker - Exposure
  author: DhiyaneshDk
  severity: low
  description: Flask Redis Queue Docker is exposed.
  reference:
    - https://www.facebook.com/photo/?fbid=623621413141715&set=a.467014098802448
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Flask + Redis Queue + Docker"
  tags: misconfig,exposure,flask,redis,docker,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Flask + Redis Queue + Docker</title>'

      - type: status
        status:
          - 200
# digest: 4a0a0047304502203c8fb8336b3dcb9e676860fd05d9c74833ad16e9720bc855913b7ca2fa036de0022100b87928d4fb73e651d94a4edd0f6f67f23809b9362db934a0c19383f87ccad018:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_flask-redis-docker-flask-redis-queue-docker-exposure.yaml`](../../pocs/2025/2025_flask-redis-docker-flask-redis-queue-docker-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/flask-redis-docker.yaml
- https://github.com/fcakyon/flask-redis-docker
- https://testdriven.io/blog/asynchronous-tasks-with-flask-and-redis-queue/
- https://medium.com/@volochkov/asynchronous-tasks-with-flask-rq-and-redis-in-docker-fcc61033e1b
- https://blog.abbasmj.com/implementing-redis-task-queues-and-deploying-on-docker-compose
- https://dev.to/rahatnaqvi/how-i-built-a-flask-celery-redis-stack-with-docker-4l97
- https://medium.com/@engr.tanveersultan53/setting-up-redis-with-flask-and-docker-4e4ee42d3292
- https://nickjanetakis.com/blog/dockerize-a-flask-celery-and-redis-application-with-docker-compose
- https://oneuptime.com/blog/post/2026-03-20-portainer-flask-redis-celery/view
- https://stackoverflow.com/questions/78203700/how-do-i-connect-to-redis-in-a-container-from-a-flask-app
- https://hub.docker.com/r/rbekker87/flask-redis
