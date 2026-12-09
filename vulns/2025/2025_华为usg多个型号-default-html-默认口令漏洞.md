---
title: 华为USG多个型号 /default.html 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令,两高一弱2025
vendor: 华为
product: 华为USG
published: '2025-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DDff5GqSWGTNaz0aCkFFIMuZgda8hHRmYG4lI-V_d5ozR1zKrI2_4y9N0BzU7St69B27lQKcxbqrgcMUM8gMHwYtFFrh5vtMcjCOVIcfDcJl
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-16463
- https://baizesec.github.io/bylibrary/%E9%80%9F%E6%9F%A5%E8%A1%A8/%E5%B8%B8%E8%A7%81%E4%BA%A7%E5%93%81%E5%BC%B1%E5%8F%A3%E4%BB%A4/
- https://www.cnblogs.com/chenhongbo-cn/p/19565531
- https://blog.csdn.net/qq_45290991/article/details/117924699
- https://www.cnblogs.com/Fluorescence-tjy/p/14489847.html
- https://support.huawei.com/enterprise/en/doc/EDOC1000179232/11be38e5/restoring-the-administrator-password
- https://www.raiz.com.cn/news/132.html
- https://blog.csdn.net/qq_45392321/article/details/108306093
- https://support.huawei.com/enterprise/zh/doc/EDOC1000160160/11be38e5
---

# 华为USG多个型号 /default.html 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DDff5GqSWGTNaz0aCkFFIMuZgda8hHRmYG4lI-V_d5ozR1zKrI2_4y9N0BzU7St69B27lQKcxbqrgcMUM8gMHwYtFFrh5vtMcjCOVIcfDcJl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令,两高一弱2025
- **影响产品**：华为USG
- **收录日期**：2025-08-08
- **PoC 状态**：Not yet public

## 描述

华为USG系列设备存在弱口令问题，攻击者可以通过尝试默认或弱密码登录设备，从而获取管理员权限，进一步控制设备，可能导致敏感信息泄露、设备配置被篡改等安全问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2021-16463
- https://baizesec.github.io/bylibrary/%E9%80%9F%E6%9F%A5%E8%A1%A8/%E5%B8%B8%E8%A7%81%E4%BA%A7%E5%93%81%E5%BC%B1%E5%8F%A3%E4%BB%A4/
- https://www.cnblogs.com/chenhongbo-cn/p/19565531
- https://blog.csdn.net/qq_45290991/article/details/117924699
- https://www.cnblogs.com/Fluorescence-tjy/p/14489847.html
- https://support.huawei.com/enterprise/en/doc/EDOC1000179232/11be38e5/restoring-the-administrator-password
- https://www.raiz.com.cn/news/132.html
- https://blog.csdn.net/qq_45392321/article/details/108306093
- https://support.huawei.com/enterprise/zh/doc/EDOC1000160160/11be38e5
