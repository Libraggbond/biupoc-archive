---
title: 中科网威安全网关 arping 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: 中科网威安全网关
published: '2024-12-17 18:38:40'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JBbZ4DK9-WlhsPbPHLGJYNLVMDFFqDVfDwh-mC9cOS7t9GNLTKVA_Dbef4PJKNunLAQ0p0MsF2RYx9D6W_NqMSeG5XY1DQ-Sxws1iD38PYwGS0c
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81%E7%A7%91%E6%8A%80/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81anysec%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3arping%E5%AD%98%E5%9C%A8%E5%90%8E%E5%8F%B0%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_71944965/article/details/145159236
- https://github.com/Nriver/wy876-POC
- https://cn-sec.com/archives/3545926.html
- https://bdziyi.com/54757/
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 中科网威安全网关 arping 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JBbZ4DK9-WlhsPbPHLGJYNLVMDFFqDVfDwh-mC9cOS7t9GNLTKVA_Dbef4PJKNunLAQ0p0MsF2RYx9D6W_NqMSeG5XY1DQ-Sxws1iD38PYwGS0c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：中科网威安全网关
- **收录日期**：2024-12-17 18:38:40
- **PoC 状态**：Not yet public

## 描述

远程命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81%E7%A7%91%E6%8A%80/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81anysec%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3arping%E5%AD%98%E5%9C%A8%E5%90%8E%E5%8F%B0%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_71944965/article/details/145159236
- https://github.com/Nriver/wy876-POC
- https://cn-sec.com/archives/3545926.html
- https://bdziyi.com/54757/
- https://zhuanlan.zhihu.com/p/1932214870562047555
