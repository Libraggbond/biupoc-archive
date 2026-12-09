---
title: Cisco IOS WebVPN/SSLVPN HTTPS报文 远程拒绝服务漏洞
cve: ''
severity: 高危
type: 拒绝服务
vendor: cisco
product: Cisco IOS
published: '2009-03-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mDa2oRYBdBmI5UL_k5BGGMWSQ_D-YLhZYgqs646Ek45ZYoX4M5aAJW15oPZpVs5IIaN2AlxLuZKWAlBefsTyzscCY9iQJPzPE898hEsZUNTMITP64w
references:
- https://stack.chaitin.com/vuldb/detail/cf8fa969-d2de-45d5-9d06-8e304e109630
---

# Cisco IOS WebVPN/SSLVPN HTTPS报文 远程拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mDa2oRYBdBmI5UL_k5BGGMWSQ_D-YLhZYgqs646Ek45ZYoX4M5aAJW15oPZpVs5IIaN2AlxLuZKWAlBefsTyzscCY9iQJPzPE898hEsZUNTMITP64w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：拒绝服务
- **影响产品**：Cisco IOS
- **收录日期**：2009-03-28
- **PoC 状态**：Not yet public

## 描述

Cisco IOS是美国思科（Cisco）公司为其网络设备开发的操作系统。 Cisco SSLVPN功能是增强版本的WebVPN功能，允许Internet中任意位置的用户远程访问企业站点。 如果接收到了特制的HPPTS报文，配置了SSLVPN功能的设备可能重载或挂起。必须完成SSLVPN功能相关TCP端口的三重握手才可以成功利用这个漏洞，但无需认证。SSLVPN默认的TCP端口号为443。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/cf8fa969-d2de-45d5-9d06-8e304e109630
