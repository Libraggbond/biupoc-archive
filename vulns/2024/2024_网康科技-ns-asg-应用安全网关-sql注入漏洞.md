---
title: 网康科技 NS-ASG 应用安全网关 SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 网康
product: NS-ASG应用安全网关
published: '2024-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/x0uhyjO4BEFyYTZBplfrttPNLf43pZKYbdk523pA0JRxSOqaY_6ZKILGkgeqoKYx9jI35MhATRyncmzKa_KpxXRFggY9Tq3nZEK-65Svg3qS
references:
- https://www.ddpoc.com/DVB-2024-6429.html
---

# 网康科技 NS-ASG 应用安全网关 SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/x0uhyjO4BEFyYTZBplfrttPNLf43pZKYbdk523pA0JRxSOqaY_6ZKILGkgeqoKYx9jI35MhATRyncmzKa_KpxXRFggY9Tq3nZEK-65Svg3qS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：NS-ASG应用安全网关
- **收录日期**：2024-03-14
- **PoC 状态**：Not yet public

## 描述

网康科技的NS-ASG应用安全网关是一款软硬件一体化的产品，集成了SSL和IPSec，旨在保障业务访问的安全性，适配所有移动终端，提供多种链路均衡和选择技术，支持多种认证方式灵活组合，以及内置短信认证、LDAP令牌、USBKEY等多达13种认证方式。网康科技 NS-ASG Application Security Gateway6.3存在一个SQL注入漏洞，由于/vpnweb/index.php?para=index中对参数check_VirtualSiteId没有进行严格的过滤和校验，未经身份验证的攻击者可以远程发起攻击获取服务器敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6429.html
