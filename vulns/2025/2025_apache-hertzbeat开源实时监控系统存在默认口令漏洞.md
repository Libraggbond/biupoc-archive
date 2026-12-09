---
title: Apache-HertzBeat开源实时监控系统存在默认口令漏洞
cve: ''
severity: 中危
type: 弱口令
vendor: apache
product: HertzBeat
published: '2025-02-18'
poc: Public
language: http
source: https://www.ddpoc.com/DVB-2025-8780.html
biupoc_url: https://poc.biu.life/ti/y1yMhMdIH96nLAoI3iNJeUoUGJ6ALEQCnmkVpDXpV8peuZzVEXfMuhLNX9_9F3ZJ-xNH3-IWpmbXJJrJqypptJQdIlL1AevAIICIWxj8SRw5pUooFHLvz9EEfw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Apache/Apache-HertzBeat%E5%BC%80%E6%BA%90%E5%AE%9E%E6%97%B6%E7%9B%91%E6%8E%A7%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E9%BB%98%E8%AE%A4%E5%8F%A3%E4%BB%A4%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/2303_77176437/article/details/144184243
- https://cn-sec.com/archives/3476346.html
- https://www.ddpoc.com/DVB-2025-8780.html
- https://cn-sec.com/archives/3494064.html
- https://github.com/Nriver/wy876-POC
- https://hertzbeat.apache.org/docs/start/account-modify/
---

# Apache-HertzBeat开源实时监控系统存在默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/y1yMhMdIH96nLAoI3iNJeUoUGJ6ALEQCnmkVpDXpV8peuZzVEXfMuhLNX9_9F3ZJ-xNH3-IWpmbXJJrJqypptJQdIlL1AevAIICIWxj8SRw5pUooFHLvz9EEfw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：弱口令
- **影响产品**：HertzBeat
- **收录日期**：2025-02-18
- **PoC 状态**：Public

## 描述

Apache-HertzBeat开源实时监控系统存在默认口令漏洞。 攻击者可能利用弱口令导致系统、应用程序或账户遭受未经授权的访问、信息泄露或其他安全风险。

## PoC

```http
# Apache-HertzBeat开源实时监控系统存在默认口令漏洞

HertzBeat(赫兹跳动) 是一个开源实时监控系统，无需Agent，性能集群，兼容Prometheus，自定义监控和状态页构建能力。HertzBeat 的强大自定义，多类型支持，高性能，易扩展，希望能帮助用户快速构建自有监控系统。HertzBeat(赫兹跳动) 开源实时监控系统存在默认口令漏洞。



## fofa



```javascript

app="HertzBeat-实时监控系统"

```



![](https://cdn.nlark.com/yuque/0/2024/png/29512878/1731984344118-f35cf51e-396b-4c72-958e-32a2ce31f18e.png)



## poc

```java

默认账号密码 admin/hertzbeat

```



![](https://cdn.nlark.com/yuque/0/2024/png/29512878/1731984356948-93102e68-6ce3-49cd-8bb6-44ceb8143325.png)
```

独立文件：[`pocs/2025/2025_apache-hertzbeat开源实时监控系统存在默认口令漏洞.http`](../../pocs/2025/2025_apache-hertzbeat开源实时监控系统存在默认口令漏洞.http)


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Apache/Apache-HertzBeat%E5%BC%80%E6%BA%90%E5%AE%9E%E6%97%B6%E7%9B%91%E6%8E%A7%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E9%BB%98%E8%AE%A4%E5%8F%A3%E4%BB%A4%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/2303_77176437/article/details/144184243
- https://cn-sec.com/archives/3476346.html
- https://www.ddpoc.com/DVB-2025-8780.html
- https://cn-sec.com/archives/3494064.html
- https://github.com/Nriver/wy876-POC
- https://hertzbeat.apache.org/docs/start/account-modify/
