---
title: 'nginx-vhost-traffic-status: Nginx Vhost Traffic Status'
cve: ''
severity: 低危
type: ''
vendor: f5
product: Nginx
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/nginx/nginx-vhost-traffic-status.yaml
biupoc_url: https://poc.biu.life/ti/7cBeZdllSYkhnK-zIDo-MMVB8jDjVXHhaYmmySaSjmROAw0gGCPGZYGuEjkQkPkEKQD9igbynZvukTIFPjuc78Q_
references:
- https://github.com/vozlt/nginx-module-vts
- https://www.tenable.com/plugins/was/112922
- https://docs.influxdata.com/telegraf/v1/input-plugins/nginx_vts/
- https://learn.netdata.cloud/docs/collecting-metrics/collectors/web-servers-and-proxies/nginx-vts
- https://github.com/topics/nginx-vhost-traffic-status
- https://blogs.q21.in/installing-nginx-with-vts-virtual-host-traffic-status-module-on-ubuntu-2404
- https://www.getpagespeed.com/server-setup/nginx/nginx-vts-module
- https://wp.huangshiyang.com/nginx-virtual-host-traffic-status-module
- https://medium.com/@ozanbozkurtt96/nginx-vts-monitoring-prometheus-ve-grafana-integration-3e31ed568504
- https://s4e.io/tools/nginx-vhost-traffic-status-scanner
---

# nginx-vhost-traffic-status: Nginx Vhost Traffic Status

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7cBeZdllSYkhnK-zIDo-MMVB8jDjVXHhaYmmySaSjmROAw0gGCPGZYGuEjkQkPkEKQD9igbynZvukTIFPjuc78Q_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Nginx
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Nginx Vhost Traffic status is exposed.

## PoC

```yaml
id: nginx-vhost-traffic-status

info:
  name: Nginx Vhost Traffic Status
  author: geeknik
  severity: low
  description: Nginx Vhost Traffic status is exposed.
  reference:
    - https://github.com/vozlt/nginx-module-vts
  metadata:
    max-request: 1
  tags: status,nginx,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/status"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Nginx Vhost Traffic Status"
          - "Host"
          - "Zone"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022050940c10a9b3efd0d121aeb8fda3e7087eaada9b12cd75b6042f2fd89009ceab022052ac2d75c4b4fb4b968daa58dda1908c3fe5d43237a4c256afc060e7cee8c20f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_nginx-vhost-traffic-status-nginx-vhost-traffic-status.yaml`](../../pocs/2025/2025_nginx-vhost-traffic-status-nginx-vhost-traffic-status.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/nginx/nginx-vhost-traffic-status.yaml
- https://github.com/vozlt/nginx-module-vts
- https://www.tenable.com/plugins/was/112922
- https://docs.influxdata.com/telegraf/v1/input-plugins/nginx_vts/
- https://learn.netdata.cloud/docs/collecting-metrics/collectors/web-servers-and-proxies/nginx-vts
- https://github.com/topics/nginx-vhost-traffic-status
- https://blogs.q21.in/installing-nginx-with-vts-virtual-host-traffic-status-module-on-ubuntu-2404
- https://www.getpagespeed.com/server-setup/nginx/nginx-vts-module
- https://wp.huangshiyang.com/nginx-virtual-host-traffic-status-module
- https://medium.com/@ozanbozkurtt96/nginx-vts-monitoring-prometheus-ve-grafana-integration-3e31ed568504
- https://s4e.io/tools/nginx-vhost-traffic-status-scanner
