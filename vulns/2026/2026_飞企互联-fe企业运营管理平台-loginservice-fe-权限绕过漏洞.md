---
title: 飞企互联 FE企业运营管理平台 /loginService.fe 权限绕过漏洞
cve: ''
severity: 高危
type: 权限绕过
vendor: 飞企互联
product: 飞企互联FE企业运营管理平台
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BdkjBuzJy-N4LJjARA8Qku3gV6L7icq9ogfKWV0QnTKLNSSUoW_ibrKbU_FewupZzJeTbKHpafj4oaHy9x_dpqFdY0ZJCHCl1EvUV9cl-OsknprbhFgGa05I2ahZm9y6fDOWiJMx
references:
- https://www.mhtsec.com/306/
- https://cn-sec.com/archives/2366114.html
- https://github.com/zan8in/wy876-POC/blob/main/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94-FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E7%99%BB%E5%BD%95%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2479742
- https://github.com/DMW11525708/wiki/blob/main/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E2%BB%9C%E4%BC%81%E4%BA%92%E8%81%94loginService%E4%BB%BB%E6%84%8F%E7%99%BB%E5%BD%95.md
- https://github.com/MD-SEC/MDPOCS/blob/main/Feiqihulian_FE_Login_Bypass_Exp.py
- https://blog.csdn.net/qq_36618918/article/details/136942769
---

# 飞企互联 FE企业运营管理平台 /loginService.fe 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BdkjBuzJy-N4LJjARA8Qku3gV6L7icq9ogfKWV0QnTKLNSSUoW_ibrKbU_FewupZzJeTbKHpafj4oaHy9x_dpqFdY0ZJCHCl1EvUV9cl-OsknprbhFgGa05I2ahZm9y6fDOWiJMx) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：权限绕过
- **影响产品**：飞企互联FE企业运营管理平台
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

飞企互联 FE企业运营管理平台是飞企互联科技（深圳）有限公司推出的一体化企业运营管理平台，提供组织管理、流程管理、人力资源管理、财务管理、客户关系管理等核心功能，广泛应用于大中型企业的数字化转型和业务流程优化。飞企互联 FE企业运营管理平台 /loginService.fe 接口存在权限绕过漏洞，攻击者可通过访问特定端点绕过身份验证，获取管理员权限访问系统后台，可能导致敏感数据泄露、系统配置被篡改、业务流程被恶意控制等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.mhtsec.com/306/
- https://cn-sec.com/archives/2366114.html
- https://github.com/zan8in/wy876-POC/blob/main/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94-FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E7%99%BB%E5%BD%95%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2479742
- https://github.com/DMW11525708/wiki/blob/main/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E2%BB%9C%E4%BC%81%E4%BA%92%E8%81%94loginService%E4%BB%BB%E6%84%8F%E7%99%BB%E5%BD%95.md
- https://github.com/MD-SEC/MDPOCS/blob/main/Feiqihulian_FE_Login_Bypass_Exp.py
- https://blog.csdn.net/qq_36618918/article/details/136942769
