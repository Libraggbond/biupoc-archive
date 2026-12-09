---
title: 启明星辰天清汉马VPN /vpn/user/download/client 目录遍历漏洞
cve: ''
severity: 中危
type: 目录遍历,文件读取
vendor: 启明星辰
product: 启明星辰天清汉马VPN
published: '2024-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cCgvuMrBmGqb85JlysyTZhCYV8H5GxqFUWTdeya7QMZD5XwXlFJsEkDfH0HM5GuxT1BgkP4n0PXysDqCW1rl2iT5Dwf_s5rt8sU3ZKAiQdH--65FNd_RO6Gst8yEAeUxfJZR
references:
- https://gobysec.net/updates#Venustech
---

# 启明星辰天清汉马VPN /vpn/user/download/client 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cCgvuMrBmGqb85JlysyTZhCYV8H5GxqFUWTdeya7QMZD5XwXlFJsEkDfH0HM5GuxT1BgkP4n0PXysDqCW1rl2iT5Dwf_s5rt8sU3ZKAiQdH--65FNd_RO6Gst8yEAeUxfJZR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：目录遍历,文件读取
- **影响产品**：启明星辰天清汉马VPN
- **收录日期**：2024-07-19
- **PoC 状态**：Not yet public

## 描述

启明星辰天清汉马VPN /vpn/user/download/client 接口 ostype 参数存在任意文件读取漏洞，攻击者可以通过漏洞读取服务器上的敏感文件，包括配置文件、保存的账号密码等敏感信息从而导致进一步攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Venustech
