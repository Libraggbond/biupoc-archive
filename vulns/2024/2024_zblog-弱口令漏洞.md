---
title: zBlog 弱口令漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: ''
product: zBlog
published: '2024-02-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MnjZ-X43DEj7gem3E5mZde6jCuA9Zm-7ajRovQ5LWjTt-oQ-cBT0k9JjFeH5CA
references:
- https://blog.csdn.net/weixin_71529930/article/details/137401680
- https://www.cnblogs.com/backlion/p/9007304.html
- https://www.btmc.edu.cn/wlxxzx/info/1063/2095.htm
- https://vulwiki.readthedocs.io/zh_CN/latest/web/weakpass/
---

# zBlog 弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MnjZ-X43DEj7gem3E5mZde6jCuA9Zm-7ajRovQ5LWjTt-oQ-cBT0k9JjFeH5CA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：zBlog
- **收录日期**：2024-02-26
- **PoC 状态**：Not yet public

## 描述

ZBlog 是一款基于 .NET 和 PHP 的开源博客程序。如果管理员使用默认的或过于简单的口令，可能会存在弱口令漏洞，这可能允许攻击者或未经授权的用户获得对系统的访问和控制权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/weixin_71529930/article/details/137401680
- https://www.cnblogs.com/backlion/p/9007304.html
- https://www.btmc.edu.cn/wlxxzx/info/1063/2095.htm
- https://vulwiki.readthedocs.io/zh_CN/latest/web/weakpass/
