---
title: 友数聚CPAS审计管理系统V4 testOpenPDF 任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: ''
product: 友数聚CPAS审计管理系统V4
published: '2026-05-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aBZa_LPQEFxlQXYkr8CXJAtRFdZF0TZp15Irr7EIDwRUAk9Dtq-VnK3ixMMej8G37b6vWfQTgbZK4wfiHeblLC5RjLjg6hihXDt2C3D6BPT7UO3JQOVjHkxZpB-UOnZHOw
references:
- https://www.ddpoc.com/DVB-2026-11224.html
- https://github.com/adysec/POC/blob/main/wpoc/%E5%8C%97%E4%BA%AC%E5%8F%8B%E6%95%B0%E8%81%9A%E7%A7%91%E6%8A%80/CPAS%E5%AE%A1%E8%AE%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xc_214/article/details/144734176
- https://cn-sec.com/archives/3594975.html
- https://cn-sec.com/archives/3675756.html
- https://download.csdn.net/blog/column/12845133/144728265
- https://www.hacktwohub.com/4935.html
---

# 友数聚CPAS审计管理系统V4 testOpenPDF 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aBZa_LPQEFxlQXYkr8CXJAtRFdZF0TZp15Irr7EIDwRUAk9Dtq-VnK3ixMMej8G37b6vWfQTgbZK4wfiHeblLC5RjLjg6hihXDt2C3D6BPT7UO3JQOVjHkxZpB-UOnZHOw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：友数聚CPAS审计管理系统V4
- **收录日期**：2026-05-19
- **PoC 状态**：Not yet public

## 描述

友数聚CPAS审计管理系统V4的testOpenPDF接口存在任意文件读取漏洞。攻击者可利用此漏洞，未经授权地读取服务器上的任意文件，包括但不限于系统配置文件和数据库配置文件等敏感信息。成功利用此漏洞可能导致企业内部敏感数据泄露，对系统的机密性和完整性构成潜在威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11224.html
- https://github.com/adysec/POC/blob/main/wpoc/%E5%8C%97%E4%BA%AC%E5%8F%8B%E6%95%B0%E8%81%9A%E7%A7%91%E6%8A%80/CPAS%E5%AE%A1%E8%AE%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xc_214/article/details/144734176
- https://cn-sec.com/archives/3594975.html
- https://cn-sec.com/archives/3675756.html
- https://download.csdn.net/blog/column/12845133/144728265
- https://www.hacktwohub.com/4935.html
