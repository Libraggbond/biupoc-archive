---
title: 飞企互联FE企业运营管理平台 loginService 权限绕过漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: 飞企互联
product: 飞企互联企业运营管理平台
published: '2024-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ER6iSVp32qymUoV-k5a5oMKd2AtbTd9I96SKGR2y5GvCivaQOnqXtGVTquYZl1SzZep5RiLDZteNUVertGaKnxz-umM9zNZaM8AnZiizqay3EOA6Hvc25HvLOqILsVzSpA
references:
- https://stack.chaitin.com/poc/detail/4553
- https://cn-sec.com/archives/2366114.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94-FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E7%99%BB%E5%BD%95%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://www.mhtsec.com/306/
- https://cloud.tencent.com/developer/article/2479742
- https://blog.csdn.net/wan___she__pi/article/details/137101523
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E2%BB%9C%E4%BC%81%E4%BA%92%E8%81%94loginService%E4%BB%BB%E6%84%8F%E7%99%BB%E5%BD%95.md
---

# 飞企互联FE企业运营管理平台 loginService 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ER6iSVp32qymUoV-k5a5oMKd2AtbTd9I96SKGR2y5GvCivaQOnqXtGVTquYZl1SzZep5RiLDZteNUVertGaKnxz-umM9zNZaM8AnZiizqay3EOA6Hvc25HvLOqILsVzSpA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：飞企互联企业运营管理平台
- **收录日期**：2024-01-18
- **PoC 状态**：Not yet public

## 描述

飞企互联FE企业运营管理平台 loginService 存在权限绕过漏洞，攻击者可获取管理员权限，接管后台

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/poc/detail/4553
- https://cn-sec.com/archives/2366114.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94-FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E7%99%BB%E5%BD%95%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://www.mhtsec.com/306/
- https://cloud.tencent.com/developer/article/2479742
- https://blog.csdn.net/wan___she__pi/article/details/137101523
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E2%BB%9C%E4%BC%81%E4%BA%92%E8%81%94loginService%E4%BB%BB%E6%84%8F%E7%99%BB%E5%BD%95.md
