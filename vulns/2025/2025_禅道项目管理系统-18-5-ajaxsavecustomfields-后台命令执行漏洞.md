---
title: 禅道项目管理系统 18.5 ajaxSaveCustomFields 后台命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: 禅道
product: 禅道项目管理系统
published: '2025-07-21 15:20:27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/X41kD0h4XuyMGYuzwepTOC-1S-T8iSoe9GnFfQCNpdeBYAMRchOOEec2uwf2pR1ifwWeJCnk4FhspNzgX4_xIT1gn1obYhcobTQkVqzVPeYTYAa9mPJd0QbYECZQIEC3dlFoedPU
references:
- https://cn-sec.com/archives/2887063.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E7%A6%85%E9%81%93/%E7%A6%85%E9%81%9318.5%E5%AD%98%E5%9C%A8%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/YuSec2021/GeneralPOC/blob/main/%E7%A6%85%E9%81%9318.5%E5%AD%98%E5%9C%A8%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/ax1sX/SecurityList/blob/main/Other_OA/Zentao.md
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
---

# 禅道项目管理系统 18.5 ajaxSaveCustomFields 后台命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X41kD0h4XuyMGYuzwepTOC-1S-T8iSoe9GnFfQCNpdeBYAMRchOOEec2uwf2pR1ifwWeJCnk4FhspNzgX4_xIT1gn1obYhcobTQkVqzVPeYTYAa9mPJd0QbYECZQIEC3dlFoedPU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：禅道项目管理系统
- **收录日期**：2025-07-21 15:20:27
- **PoC 状态**：Not yet public

## 描述

命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2887063.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E7%A6%85%E9%81%93/%E7%A6%85%E9%81%9318.5%E5%AD%98%E5%9C%A8%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/YuSec2021/GeneralPOC/blob/main/%E7%A6%85%E9%81%9318.5%E5%AD%98%E5%9C%A8%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/ax1sX/SecurityList/blob/main/Other_OA/Zentao.md
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
