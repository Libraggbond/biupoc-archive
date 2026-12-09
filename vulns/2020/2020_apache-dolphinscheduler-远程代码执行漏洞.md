---
title: Apache DolphinScheduler 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: apache
product: Apache DolphinScheduler
published: '2020-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xMdEm5Be_sSME3FvRiPKK_W0yAbxFxBYgu8XdWWPJ_bp36VRD4qkEukJHkSi8fRAv1XwssMW78NXrLS6x60JSd7v5JsjbAdJTQ
references:
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Apache%20DolphinScheduler/%EF%BC%88CVE-2020-11974%EF%BC%89Apache%20DolphinScheduler%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://github.com/hktalent/MyDocs/blob/main/Apache-DolphinScheduler%E9%AB%98%E5%8D%B1%E6%BC%8F%E6%B4%9E%EF%BC%88CVE-2020-11974%E3%80%81CVE-2020-13922%EF%BC%89.md
- https://m.freebuf.com/articles/web/250305.html
- https://www.secevery.com/toBugInfo?id=1826080202158153729
- https://nvd.nist.gov/vuln/detail/cve-2024-43202
- http://www.ol4three.com/2020/09/17/WEB/Exploit/Apache-DolphinScheduler%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-CVE-2020-11974/
- https://lists.apache.org/thread/rcbe4c248ef0c566e99fd19388a6c92aeef88167286546b675e9b1769%40%3Cdev.dolphinscheduler.apache.org%3E
- https://cn-sec.com/archives/2370413.html
- https://avd.aliyun.com/detail?id=AVD-2020-13922
- https://nvd.nist.gov/vuln/detail/CVE-2024-43202
---

# Apache DolphinScheduler 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xMdEm5Be_sSME3FvRiPKK_W0yAbxFxBYgu8XdWWPJ_bp36VRD4qkEukJHkSi8fRAv1XwssMW78NXrLS6x60JSd7v5JsjbAdJTQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Apache DolphinScheduler
- **收录日期**：2020-12-19
- **PoC 状态**：Not yet public

## 描述

Apache DolphinScheduler是Apache基金会的一个分布式的基于DAG可视化的工作流任务调度系统。 DolphinScheduler 1.2.0 and 1.2.1 存在安全漏洞，该漏洞源于使用mysql connectorj时，选择mysql作为数据库时存在远程代码执行漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Apache%20DolphinScheduler/%EF%BC%88CVE-2020-11974%EF%BC%89Apache%20DolphinScheduler%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://github.com/hktalent/MyDocs/blob/main/Apache-DolphinScheduler%E9%AB%98%E5%8D%B1%E6%BC%8F%E6%B4%9E%EF%BC%88CVE-2020-11974%E3%80%81CVE-2020-13922%EF%BC%89.md
- https://m.freebuf.com/articles/web/250305.html
- https://www.secevery.com/toBugInfo?id=1826080202158153729
- https://nvd.nist.gov/vuln/detail/cve-2024-43202
- http://www.ol4three.com/2020/09/17/WEB/Exploit/Apache-DolphinScheduler%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-CVE-2020-11974/
- https://lists.apache.org/thread/rcbe4c248ef0c566e99fd19388a6c92aeef88167286546b675e9b1769%40%3Cdev.dolphinscheduler.apache.org%3E
- https://cn-sec.com/archives/2370413.html
- https://avd.aliyun.com/detail?id=AVD-2020-13922
- https://nvd.nist.gov/vuln/detail/CVE-2024-43202
