---
title: 泛微e-mobile移动管理平台 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: 泛微
product: 泛微e-mobile移动管理平台
published: '2024-11-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7wHjOOMbiIVzMei0mmJ_fTqB_G7qbTYt2jmEo_okjUvcqCjKpRCy_uQWaFiRtV1Ezz0T0BUVLv6cG9aH7Z8MB1ksRB346TZ9aOjgv3h-
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Mobile%E7%A1%AC%E7%BC%96%E7%A0%81%E5%8F%A3%E4%BB%A4%E6%BC%8F%E6%B4%9E(XVE-2024-28095).md
- https://blog.csdn.net/qq_50822277/article/details/139961141
- https://www.yingjikeji.cn/sys-nd/475.html
- https://cn-sec.com/archives/3244638.html
- https://github.com/qingchenhh/dicer/blob/main/%E5%B8%B8%E8%A7%81%E7%9A%84%E7%B3%BB%E7%BB%9F(%E8%AE%BE%E5%A4%87)%E9%BB%98%E8%AE%A4%E5%8F%A3%E4%BB%A4%E6%94%B6%E9%9B%86.md
- https://www.weaver.com.cn/cs/security/edm20240822_kdielfrovkewpiiuyrtewtw.html
- https://cn-sec.com/archives/3291085.html
---

# 泛微e-mobile移动管理平台 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7wHjOOMbiIVzMei0mmJ_fTqB_G7qbTYt2jmEo_okjUvcqCjKpRCy_uQWaFiRtV1Ezz0T0BUVLv6cG9aH7Z8MB1ksRB346TZ9aOjgv3h-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：泛微e-mobile移动管理平台
- **收录日期**：2024-11-29
- **PoC 状态**：Not yet public

## 描述

泛微e-mobile移动管理平台是一款企业级移动办公解决方案，旨在提高企业的移动办公效率。然而，该平台存在硬编码口令的问题，攻击者可以利用这一漏洞通过暴力破解进入用户系统，造成系统破坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Mobile%E7%A1%AC%E7%BC%96%E7%A0%81%E5%8F%A3%E4%BB%A4%E6%BC%8F%E6%B4%9E(XVE-2024-28095).md
- https://blog.csdn.net/qq_50822277/article/details/139961141
- https://www.yingjikeji.cn/sys-nd/475.html
- https://cn-sec.com/archives/3244638.html
- https://github.com/qingchenhh/dicer/blob/main/%E5%B8%B8%E8%A7%81%E7%9A%84%E7%B3%BB%E7%BB%9F(%E8%AE%BE%E5%A4%87)%E9%BB%98%E8%AE%A4%E5%8F%A3%E4%BB%A4%E6%94%B6%E9%9B%86.md
- https://www.weaver.com.cn/cs/security/edm20240822_kdielfrovkewpiiuyrtewtw.html
- https://cn-sec.com/archives/3291085.html
