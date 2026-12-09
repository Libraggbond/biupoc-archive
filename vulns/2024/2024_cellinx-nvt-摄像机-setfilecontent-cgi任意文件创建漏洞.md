---
title: Cellinx NVT 摄像机 SetFileContent.cgi任意文件创建漏洞
cve: ''
severity: 高危
type: 任意文件写入
vendor: ''
product: Cellinx NVT
published: '2024-01-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TYIvpAdWxrQl7dsnWVsQZWRgQqGXtrZUUwNg6-gDckwMmAZkt4mqe2nt0nz5-Uhnrkh0BwCkR-I6HmNmePiXDg_B0Bv5wuc2sfVG0CKxailaJw5gCoOWil2TGw
references:
- https://www.ddpoc.com/DVB-2024-5967.html
---

# Cellinx NVT 摄像机 SetFileContent.cgi任意文件创建漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TYIvpAdWxrQl7dsnWVsQZWRgQqGXtrZUUwNg6-gDckwMmAZkt4mqe2nt0nz5-Uhnrkh0BwCkR-I6HmNmePiXDg_B0Bv5wuc2sfVG0CKxailaJw5gCoOWil2TGw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件写入
- **影响产品**：Cellinx NVT
- **收录日期**：2024-01-15
- **PoC 状态**：Not yet public

## 描述

Cellinx NVT IP PTZ是韩国Cellinx公司的一个摄像机设备，攻击者可通过 SetFileContent.cgi 创建和写入任意文件，如覆盖/etc/passwd 等获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-5967.html
