---
title: Meshery /api/system/fileDownload 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: meshery
product: Meshery
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/42BlynHTjU6LPp8oiX7szsf240BEVwKowo1UI2bi--smKThOT5Ul38kimUu3m7KG1weeB4l0JpBsd1NRZL3YQQPr83ZcdyOJGhIquo0Y
references:
- https://github.com/meshery/meshery/issues/18375
- https://github.com/meshery/meshery/blob/master/server/router/server.go
- https://docs.meshery.io/project/security-vulnerabilities/
- https://github.com/meshery/meshery
---

# Meshery /api/system/fileDownload 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/42BlynHTjU6LPp8oiX7szsf240BEVwKowo1UI2bi--smKThOT5Ul38kimUu3m7KG1weeB4l0JpBsd1NRZL3YQQPr83ZcdyOJGhIquo0Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：Meshery
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

Meshery 平台 /api/system/fileDownload 接口存在未授权任意文件读取漏洞，该接口未对传入的 file 参数做路径安全校验与权限控制，攻击者可构造 ../ 目录穿越字符，直接读取服务器上 /etc/passwd 等任意系统敏感文件，导致配置信息、密钥、用户凭证等核心数据泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/meshery/meshery/issues/18375
- https://github.com/meshery/meshery/blob/master/server/router/server.go
- https://docs.meshery.io/project/security-vulnerabilities/
- https://github.com/meshery/meshery
