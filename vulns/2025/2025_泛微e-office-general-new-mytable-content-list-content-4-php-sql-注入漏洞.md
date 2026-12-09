---
title: 泛微E-Office /general/new_mytable/content_list/content_-4.php SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI
vendor: 泛微
product: 泛微E Office
published: '2025-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/M-QYhQx47v9TrI2MnK-q8sq6S7u9V5yvh417qrc4RlqwOaPQ2YkC7Uqy7L8mGbRUolT5beVPFBlkATO7XScj1l9k3b5iZV6KtXU6AwkMnFQXJiQ0ckxt3ODkdSJ_nsp4QrQ
references:
- https://mrxn.net/jswz/eoffice-general-new_mytable-content_list-content-sqli.html
- https://mrxn.net/jswz/eoffice-general-new_mytable-block_content-sqli.html
- https://disk.scan.cm/All_wiki/Some-PoC-oR-ExP-master/%E6%B3%9B%E5%BE%AEOA/%E6%9F%A5%E8%AF%A2%E6%B8%85%E5%8D%95.txt?hash=6b2qz0V8
- https://qkl.seebug.org/vuldb/ssvid-92296
- https://www.cnblogs.com/AtesetEnginner/p/13185614.html
---

# 泛微E-Office /general/new_mytable/content_list/content_-4.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/M-QYhQx47v9TrI2MnK-q8sq6S7u9V5yvh417qrc4RlqwOaPQ2YkC7Uqy7L8mGbRUolT5beVPFBlkATO7XScj1l9k3b5iZV6KtXU6AwkMnFQXJiQ0ckxt3ODkdSJ_nsp4QrQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI
- **影响产品**：泛微E Office
- **收录日期**：2025-03-21
- **PoC 状态**：Not yet public

## 描述

泛微E-Office是一款标准化的协同 OA 办公软件，泛微协同办公产品系列成员之一，旨在为企业提供移动化、无纸化、数字化的办公平台。该漏洞存在于泛微E-Office的 /general/new_mytable/content_list/content_-4.php 接口，攻击者可以通过SQL注入获取数据库中的敏感信息（如管理员后台密码、用户个人信息），甚至在高权限下执行命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/eoffice-general-new_mytable-content_list-content-sqli.html
- https://mrxn.net/jswz/eoffice-general-new_mytable-block_content-sqli.html
- https://disk.scan.cm/All_wiki/Some-PoC-oR-ExP-master/%E6%B3%9B%E5%BE%AEOA/%E6%9F%A5%E8%AF%A2%E6%B8%85%E5%8D%95.txt?hash=6b2qz0V8
- https://qkl.seebug.org/vuldb/ssvid-92296
- https://www.cnblogs.com/AtesetEnginner/p/13185614.html
