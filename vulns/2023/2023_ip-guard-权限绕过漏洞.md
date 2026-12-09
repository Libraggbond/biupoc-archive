---
title: IP-guard 权限绕过漏洞
cve: ''
severity: 严重
type: 鉴权绕过
vendor: ''
product: IpGuard
published: '2023-11-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7mCyB5QhDej4oGYrBjVNLcmrcLc1Kn6tvGEOXqMg5fAcuCvXbX5NZm-RGkY-VOYJivwAQ58F
references:
- https://y4tacker.github.io/2024/04/17/year/2024/4/IP-Guard%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%B5%85%E6%9E%90/
- https://x.threatbook.com/v5/article?threatInfoID=106893
- https://www.secrss.com/articles/65343?app=1
- https://rivers.chaitin.cn/blog/cq941210lnechd242lo0
- https://github.com/adysec/POC/blob/main/wpoc/IP%20guard%20WebServer/IP-guard-WebServer%E5%AD%98%E5%9C%A8%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E(QVD-2024-14103).md
- https://www.venustech.com.cn/new_type/aqtg/20240419/27342.html
- https://avd.aliyun.com/detail?id=AVD-2024-1718774
- https://github.com/index2014/IP-Guard-getdatarecord-checker
- https://net.jsut.edu.cn/_t149/2024/0508/c2331a179029/page.htm
- https://cn-sec.com/archives/2672627.html
- https://www.sangfor.com/farsight-labs-threat-intelligence/cybersecurity/ip-guard-webserver-permission-bypass-vulnerability
- https://rustlang.rs/posts/ip-guard-auth-bypass/
---

# IP-guard 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7mCyB5QhDej4oGYrBjVNLcmrcLc1Kn6tvGEOXqMg5fAcuCvXbX5NZm-RGkY-VOYJivwAQ58F) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：鉴权绕过
- **影响产品**：IpGuard
- **收录日期**：2023-11-16
- **PoC 状态**：Not yet public

## 描述

IP-guard 存在权限绕过漏洞，攻击者可绕过权限校验执行上传文件，删除任意文件，下载任意文件等危险操作

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://y4tacker.github.io/2024/04/17/year/2024/4/IP-Guard%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%B5%85%E6%9E%90/
- https://x.threatbook.com/v5/article?threatInfoID=106893
- https://www.secrss.com/articles/65343?app=1
- https://rivers.chaitin.cn/blog/cq941210lnechd242lo0
- https://github.com/adysec/POC/blob/main/wpoc/IP%20guard%20WebServer/IP-guard-WebServer%E5%AD%98%E5%9C%A8%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E(QVD-2024-14103).md
- https://www.venustech.com.cn/new_type/aqtg/20240419/27342.html
- https://avd.aliyun.com/detail?id=AVD-2024-1718774
- https://github.com/index2014/IP-Guard-getdatarecord-checker
- https://net.jsut.edu.cn/_t149/2024/0508/c2331a179029/page.htm
- https://cn-sec.com/archives/2672627.html
- https://www.sangfor.com/farsight-labs-threat-intelligence/cybersecurity/ip-guard-webserver-permission-bypass-vulnerability
- https://rustlang.rs/posts/ip-guard-auth-bypass/
