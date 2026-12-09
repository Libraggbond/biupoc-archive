---
title: 宇视科技 Uniview /Interface/DevManage/VM.php 命令注入漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Uniview
published: '2024-10-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/C_0Pt8HoT9myZ9XKIUsaqYnbSRqolT8AaUt7frvq6hVPz7FQX1LT8pppTt6Rk9_k3a83rlgSvJj_n1SfKswpO4PxkncSgOI16aJqmo4gBflJ7DhABJHhkR7AO9SC0A
references:
- https://www.akamai.com/zh/blog/security-research/netkiller-condi-botnet-exploits-camera
- https://avd.aliyun.com/detail?id=AVD-2024-0778
- https://cve.imfht.com/detail/CVE-2024-0778
- https://cn-sec.com/archives/4831336.html
- https://www.gm7.org/archives/32201
- https://cn-sec.com/archives/4808540.html
- https://cnblogs.com/charon1937/p/14076819.html
- https://cnblogs.com/charon1937/p/14076959.html
- https://blog.wuyaoxuexi.cn/archives/117
- https://nvd.nist.gov/vuln/detail/CVE-2024-0778
---

# 宇视科技 Uniview /Interface/DevManage/VM.php 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C_0Pt8HoT9myZ9XKIUsaqYnbSRqolT8AaUt7frvq6hVPz7FQX1LT8pppTt6Rk9_k3a83rlgSvJj_n1SfKswpO4PxkncSgOI16aJqmo4gBflJ7DhABJHhkR7AO9SC0A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Uniview
- **收录日期**：2024-10-25
- **PoC 状态**：Not yet public

## 描述

远程命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.akamai.com/zh/blog/security-research/netkiller-condi-botnet-exploits-camera
- https://avd.aliyun.com/detail?id=AVD-2024-0778
- https://cve.imfht.com/detail/CVE-2024-0778
- https://cn-sec.com/archives/4831336.html
- https://www.gm7.org/archives/32201
- https://cn-sec.com/archives/4808540.html
- https://cnblogs.com/charon1937/p/14076819.html
- https://cnblogs.com/charon1937/p/14076959.html
- https://blog.wuyaoxuexi.cn/archives/117
- https://nvd.nist.gov/vuln/detail/CVE-2024-0778
