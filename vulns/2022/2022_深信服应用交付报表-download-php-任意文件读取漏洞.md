---
title: 深信服应用交付报表 /download.php 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 深信服
product: 深信服应用交付报表
published: '2022-09-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pw8-TyIvJ4mQlx8bFoNGVOFQY3fAtXSo1yOFs3GFGRUUA_Sqpl0nUEJsCVpo9QR3pDs7lV45ExBSuReUan9w6vPIuz0uvH2e91DiHsp-4VJRcE-IS2wNykbMqpzo
references:
- https://www.cnblogs.com/pursue-security/p/17666147.html
- https://stack.chaitin.com/vuldb/detail/46f4649f-1b89-4460-8b3a-d2173e97348c
- https://zhuanlan.zhihu.com/p/637165319
- https://www.saury.net/2100.html
- https://www.ddpoc.com/DVB-2023-4519.html
- https://rivers.chaitin.cn/vuldb/46f4649f-1b89-4460-8b3a-d2173e97348c
- https://github.com/achuna33/MYExploit/blob/master/src/main/java/com/achuna33/Controllers/SangForController.java
- https://peiqi.wgpsec.org/wiki/webapp/%E6%B7%B1%E4%BF%A1%E6%9C%8D/%E6%B7%B1%E4%BF%A1%E6%9C%8D%20%E5%BA%94%E7%94%A8%E4%BA%A4%E4%BB%98%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20login%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://blog.csdn.net/e4f5g6h/article/details/152163778
---

# 深信服应用交付报表 /download.php 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pw8-TyIvJ4mQlx8bFoNGVOFQY3fAtXSo1yOFs3GFGRUUA_Sqpl0nUEJsCVpo9QR3pDs7lV45ExBSuReUan9w6vPIuz0uvH2e91DiHsp-4VJRcE-IS2wNykbMqpzo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：深信服应用交付报表
- **收录日期**：2022-09-09
- **PoC 状态**：Not yet public

## 描述

深信服 应用交付报表系统 download.php 文件存在任意文件读取漏洞，攻击者通过漏洞可以下载服务器任意文件

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/pursue-security/p/17666147.html
- https://stack.chaitin.com/vuldb/detail/46f4649f-1b89-4460-8b3a-d2173e97348c
- https://zhuanlan.zhihu.com/p/637165319
- https://www.saury.net/2100.html
- https://www.ddpoc.com/DVB-2023-4519.html
- https://rivers.chaitin.cn/vuldb/46f4649f-1b89-4460-8b3a-d2173e97348c
- https://github.com/achuna33/MYExploit/blob/master/src/main/java/com/achuna33/Controllers/SangForController.java
- https://peiqi.wgpsec.org/wiki/webapp/%E6%B7%B1%E4%BF%A1%E6%9C%8D/%E6%B7%B1%E4%BF%A1%E6%9C%8D%20%E5%BA%94%E7%94%A8%E4%BA%A4%E4%BB%98%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20login%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://blog.csdn.net/e4f5g6h/article/details/152163778
