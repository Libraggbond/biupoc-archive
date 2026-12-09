---
title: 新华通软件云平台 Default.aspx 登录绕过漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: ''
product: 新华通软件云平台
published: '2025-07-14 16:29:53'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WQkNPmPasZuCSMGqUgZ_Jf6xZoDXuiT_m0wQABHJ42sx4xGOifAUW5L0MWuVN8Q1X2JwoTc5TPuDK_RCArRoIGh-3rRggF8zwutF3lQ0_YbyF3A
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%8F%A0%E6%B5%B7%E6%96%B0%E5%8D%8E%E9%80%9A%E8%BD%AF%E4%BB%B6%E8%82%A1%E4%BB%BD%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/%E7%8F%A0%E6%B5%B7%E6%96%B0%E5%8D%8E%E9%80%9A%E8%BD%AF%E4%BB%B6%E8%82%A1%E4%BB%BD%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E4%BA%91%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E7%99%BB%E5%BD%95%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3110585.html
- https://cn-sec.com/archives/4118280.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E7%8F%A0%E6%B5%B7%E6%96%B0%E5%8D%8E%E9%80%9A%E8%BD%AF%E4%BB%B6%E8%82%A1%E4%BB%BD%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/%E7%8F%A0%E6%B5%B7%E6%96%B0%E5%8D%8E%E9%80%9A%E8%BD%AF%E4%BB%B6%E8%82%A1%E4%BB%BD%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E4%BA%91%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E7%99%BB%E5%BD%95%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://github.com/Nriver/wy876-POC
- http://16hangbo.com/jsrz/956.html
---

# 新华通软件云平台 Default.aspx 登录绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WQkNPmPasZuCSMGqUgZ_Jf6xZoDXuiT_m0wQABHJ42sx4xGOifAUW5L0MWuVN8Q1X2JwoTc5TPuDK_RCArRoIGh-3rRggF8zwutF3lQ0_YbyF3A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：新华通软件云平台
- **收录日期**：2025-07-14 16:29:53
- **PoC 状态**：Not yet public

## 描述

鉴权绕过漏洞是指攻击者通过某些手段绕过系统的正常权限验证机制，获取未授权的访问或执行权限。这种漏洞通常存在于身份验证、授权检查、权限控制等环节的不足或缺陷中，使得未经授权的用户能够访问或操作敏感数据、执行关键操作，甚至获取系统控制权。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%8F%A0%E6%B5%B7%E6%96%B0%E5%8D%8E%E9%80%9A%E8%BD%AF%E4%BB%B6%E8%82%A1%E4%BB%BD%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/%E7%8F%A0%E6%B5%B7%E6%96%B0%E5%8D%8E%E9%80%9A%E8%BD%AF%E4%BB%B6%E8%82%A1%E4%BB%BD%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E4%BA%91%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E7%99%BB%E5%BD%95%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3110585.html
- https://cn-sec.com/archives/4118280.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E7%8F%A0%E6%B5%B7%E6%96%B0%E5%8D%8E%E9%80%9A%E8%BD%AF%E4%BB%B6%E8%82%A1%E4%BB%BD%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/%E7%8F%A0%E6%B5%B7%E6%96%B0%E5%8D%8E%E9%80%9A%E8%BD%AF%E4%BB%B6%E8%82%A1%E4%BB%BD%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E4%BA%91%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E7%99%BB%E5%BD%95%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://github.com/Nriver/wy876-POC
- http://16hangbo.com/jsrz/956.html
