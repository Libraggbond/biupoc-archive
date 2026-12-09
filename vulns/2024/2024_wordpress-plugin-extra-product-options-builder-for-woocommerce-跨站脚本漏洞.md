---
title: WordPress plugin Extra Product Options Builder for WooCommerce 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2024-10-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gOxms3b6Hfc9fqNbtAXHCs1neQ8FSC4itVDfFgNUWI0rHtDSLnFhsIYKL_WPlFvzTfhwP0Kg0sBy283YGcxPyQuTKGbn6UpZwZ1ADGOo5dCzFqLtDUJR_yIO3B49l6ueFzdoglnRF6t2TSH9
references: []
---

# WordPress plugin Extra Product Options Builder for WooCommerce 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gOxms3b6Hfc9fqNbtAXHCs1neQ8FSC4itVDfFgNUWI0rHtDSLnFhsIYKL_WPlFvzTfhwP0Kg0sBy283YGcxPyQuTKGbn6UpZwZ1ADGOo5dCzFqLtDUJR_yIO3B49l6ueFzdoglnRF6t2TSH9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2024-10-28
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Extra Product Options Builder for WooCommerce 1.2.133版本及之前版本存在跨站脚本漏洞，该漏洞源于在创建签名文件期间通过RednaoSerializedFields参数可以进行存储型跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
