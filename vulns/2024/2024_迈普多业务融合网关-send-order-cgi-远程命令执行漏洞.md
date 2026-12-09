---
title: 迈普多业务融合网关 send_order.cgi 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: 迈普多业务融合网关
published: '2024-08-01 18:13:47'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BKPNSfZvFEK785cnQojbBPenPL4sUkK660gpcJp4dsORpos3X9mOXLbixPneXa1_hZy3am9Zvj7JdJydqgrdC-SP_tOMTqCyXniBOm0hDR-VFr7Iz6BDX23Vhg7uXw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%BF%88%E6%99%AE%E5%A4%9A%E4%B8%9A%E5%8A%A1%E8%9E%8D%E5%90%88%E7%BD%91%E5%85%B3/%E8%BF%88%E6%99%AE%E5%A4%9A%E4%B8%9A%E5%8A%A1%E8%9E%8D%E5%90%88%E7%BD%91%E5%85%B3send_order.cgi%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2887026.html
- https://cn-sec.com/archives/2890662.html
- https://cn-sec.com/archives/3637225.html
- https://cn-sec.com/archives/2913169.html
- https://github.com/Nriver/wy876-POC
- https://www.gitlink.org.cn/dnrops/2024-HW-PocLib
- https://wiki.shikangsi.com/profile/1247/?page=3
---

# 迈普多业务融合网关 send_order.cgi 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BKPNSfZvFEK785cnQojbBPenPL4sUkK660gpcJp4dsORpos3X9mOXLbixPneXa1_hZy3am9Zvj7JdJydqgrdC-SP_tOMTqCyXniBOm0hDR-VFr7Iz6BDX23Vhg7uXw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：迈普多业务融合网关
- **收录日期**：2024-08-01 18:13:47
- **PoC 状态**：Not yet public

## 描述

远程命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%BF%88%E6%99%AE%E5%A4%9A%E4%B8%9A%E5%8A%A1%E8%9E%8D%E5%90%88%E7%BD%91%E5%85%B3/%E8%BF%88%E6%99%AE%E5%A4%9A%E4%B8%9A%E5%8A%A1%E8%9E%8D%E5%90%88%E7%BD%91%E5%85%B3send_order.cgi%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2887026.html
- https://cn-sec.com/archives/2890662.html
- https://cn-sec.com/archives/3637225.html
- https://cn-sec.com/archives/2913169.html
- https://github.com/Nriver/wy876-POC
- https://www.gitlink.org.cn/dnrops/2024-HW-PocLib
- https://wiki.shikangsi.com/profile/1247/?page=3
