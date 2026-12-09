---
title: Apache Axis2 存在Webshell后门漏洞
cve: ''
severity: 高危
type: 后门
vendor: apache
product: Axis2
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kv7gxiZQxwVKTpXGyeLbVanhXR2SGZfiujDB588IcymP4QjtiezqZCtQ8m1oVaIwEz91Wgyg1sPqOS6_thVFmbe6
references:
- https://www.ddpoc.com/DVB-2021-2096.html
---

# Apache Axis2 存在Webshell后门漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kv7gxiZQxwVKTpXGyeLbVanhXR2SGZfiujDB588IcymP4QjtiezqZCtQ8m1oVaIwEz91Wgyg1sPqOS6_thVFmbe6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：后门
- **影响产品**：Axis2
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

Axis2是下一代 Apache Axis。Axis2 虽然由 Axis 1.x 处理程序模型提供支持，但它具有更强的灵活性并可扩展到新的体系结构。Axis2默认存在弱口令，登录成功后可以部署webshell小马，从而进一步进行利用。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2096.html
