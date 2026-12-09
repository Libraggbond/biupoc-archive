---
title: 'druid-monitor: Alibaba Druid Monitor Unauthorized Access'
cve: ''
severity: 高危
type: ''
vendor: 阿里云
product: druid-monitor
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/druid-monitor.yaml
biupoc_url: https://poc.biu.life/ti/scbjJ3KtTjZqTX2X5KdsLu38XDBJTZ3OXF5Voe-O5mOjkV5Xwauk2aX5jKT3obnWAlULJCVnSIIfcoB2pO6OJT3cOKqTMNwD1g
references:
- https://beaglesecurity.com/blog/vulnerability/druid-monitor-unauthorized-access.html
- https://github.com/DVPNET/Report_Public/blob/main/Unauthorized%20Components%20-%20Unauthorized%20Access%20to%20Alibaba%20Druid.pdf
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/druid-monitor.yaml
- https://zone.ci/aliyun/ali_nonvd/253055.html
- https://zhuanlan.zhihu.com/p/673523895
- https://szczecin.github.io/2023/10/06/Druid-Session/
- https://comate.baidu.com/zh/page/43jp9un4tmz
- https://www.cnblogs.com/cwkiller/p/12483223.html
- https://avd.aliyun.com/detail?id=AVD-2021-899273
- https://bbs.huaweicloud.com/blogs/403464
- https://blog.csdn.net/qq_43936524/article/details/113820815
- https://cloud.tencent.com/developer/article/1771986
- https://blog.takake.com/posts/16557/
- https://avd.aliyun.com/detail?id=AVD-2021-883349
- https://s4e.io/tools/alibaba-druid-monitor-default-login-scanner
---

# druid-monitor: Alibaba Druid Monitor Unauthorized Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/scbjJ3KtTjZqTX2X5KdsLu38XDBJTZ3OXF5Voe-O5mOjkV5Xwauk2aX5jKT3obnWAlULJCVnSIIfcoB2pO6OJT3cOKqTMNwD1g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：druid-monitor
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Alibaba Druid Monitor is exposed.

## PoC

```yaml
id: druid-monitor

info:
  name: Alibaba Druid Monitor Unauthorized Access
  author: ohlinge
  severity: high
  description: Alibaba Druid Monitor is exposed.
  metadata:
    max-request: 1
  tags: druid,alibaba,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/druid/index.html"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'Druid Stat Index</title>'

      - type: status
        status:
          - 200
# digest: 4a0a004730450220646c64937d2a6eb59f0ff1f8909324b4c6f6ed4af9d4e18581664b3e7295fc07022100963e41611fa63e1abdbe77972a377f8991fae07a7a57eb97ed8fcc10352f7ecc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_druid-monitor-alibaba-druid-monitor-unauthorized-access.yaml`](../../pocs/2025/2025_druid-monitor-alibaba-druid-monitor-unauthorized-access.yaml)


## 参考链接

- https://beaglesecurity.com/blog/vulnerability/druid-monitor-unauthorized-access.html
- https://github.com/DVPNET/Report_Public/blob/main/Unauthorized%20Components%20-%20Unauthorized%20Access%20to%20Alibaba%20Druid.pdf
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/druid-monitor.yaml
- https://zone.ci/aliyun/ali_nonvd/253055.html
- https://zhuanlan.zhihu.com/p/673523895
- https://szczecin.github.io/2023/10/06/Druid-Session/
- https://comate.baidu.com/zh/page/43jp9un4tmz
- https://www.cnblogs.com/cwkiller/p/12483223.html
- https://avd.aliyun.com/detail?id=AVD-2021-899273
- https://bbs.huaweicloud.com/blogs/403464
- https://blog.csdn.net/qq_43936524/article/details/113820815
- https://cloud.tencent.com/developer/article/1771986
- https://blog.takake.com/posts/16557/
- https://avd.aliyun.com/detail?id=AVD-2021-883349
- https://s4e.io/tools/alibaba-druid-monitor-default-login-scanner
