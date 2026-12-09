---
title: 用友NC /fs/console 接口存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2022-11-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zGfSUXmFq4F6jfwzOIh6q7gFC_lEP_xCFMS5p4mxNwHrsSLT44e0-jwJFOeuSuAtL5_UGNDT6voe6AAGm--e35ieuMg2iuRFMEwL
references:
- https://mrxn.net/jswz/yonyou-ncc-uap-pub-fs-console-FsConsoleService-confData-sqli.html
- https://www.cnblogs.com/pursue-security/p/17685151.html
- https://www.cnblogs.com/kalixcn/p/18079025
- https://cn-sec.com/archives/1344923.html
- https://github.com/j2ekim/YonyouNC_Tip
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NCCloud%20FS%E6%96%87%E4%BB%B6%E7%AE%A1%E7%90%86SQL%E6%B3%A8%E5%85%A5.html
- https://cn-sec.com/archives/1852294.html
- https://www.saury.net/1271.html
---

# 用友NC /fs/console 接口存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zGfSUXmFq4F6jfwzOIh6q7gFC_lEP_xCFMS5p4mxNwHrsSLT44e0-jwJFOeuSuAtL5_UGNDT6voe6AAGm--e35ieuMg2iuRFMEwL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2022-11-17
- **PoC 状态**：Not yet public

## 描述

用友 NC 是一款大型 erp 企业管理系统与电子商务平台。用友 NCCloud FS文件管理登录页面对用户名参数没有过滤，存在SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-ncc-uap-pub-fs-console-FsConsoleService-confData-sqli.html
- https://www.cnblogs.com/pursue-security/p/17685151.html
- https://www.cnblogs.com/kalixcn/p/18079025
- https://cn-sec.com/archives/1344923.html
- https://github.com/j2ekim/YonyouNC_Tip
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NCCloud%20FS%E6%96%87%E4%BB%B6%E7%AE%A1%E7%90%86SQL%E6%B3%A8%E5%85%A5.html
- https://cn-sec.com/archives/1852294.html
- https://www.saury.net/1271.html
