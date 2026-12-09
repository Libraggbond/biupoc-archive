---
title: 短剧影视小程序前台 /api/ems/juhecurl 文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: ''
product: 短剧影视小程序
published: '2024-10-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_yTNOMU5c7qNQkaP6PL8IAznTm4YkxgMicd4dYl-YdibGibVbqC-iHycLu9HG30cKetxEUfOvQlP37zziImSmcdWN2HNF3caRF4TVR-Eq_riwqM3_cFGtpIctA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%9F%AD%E5%89%A7%E5%BD%B1%E8%A7%86%E5%B0%8F%E7%A8%8B%E5%BA%8F/%E7%9F%AD%E5%89%A7%E5%BD%B1%E8%A7%86%E5%B0%8F%E7%A8%8B%E5%BA%8F%E5%89%8D%E5%8F%B0juhecurl%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.gm7.org/archives/20353
- https://www.ddpoc.com/DVB-2024-8119.html
- https://cn-sec.com/archives/4818151.html
- https://cn-sec.com/archives/4826520.html
- https://www.gm7.org/archives/21516
- https://cn-sec.com/archives/2931183.html
- https://cn-sec.com/archives/3118943.html
- https://mp.weixin.qq.com/s/3WYJzQnjl8hP7oXVZUEQuA
---

# 短剧影视小程序前台 /api/ems/juhecurl 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_yTNOMU5c7qNQkaP6PL8IAznTm4YkxgMicd4dYl-YdibGibVbqC-iHycLu9HG30cKetxEUfOvQlP37zziImSmcdWN2HNF3caRF4TVR-Eq_riwqM3_cFGtpIctA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：短剧影视小程序
- **收录日期**：2024-10-18
- **PoC 状态**：Not yet public

## 描述

2024年最新新版小剧场短剧影视小程序源码+风口项目 ，短剧app 小程序，对接了易支付，在/api/controller/Ems.php 控制器中的 juhecurl 方法存在Curl_exec函数，并且传参可控，导致前台任意文件读取。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%9F%AD%E5%89%A7%E5%BD%B1%E8%A7%86%E5%B0%8F%E7%A8%8B%E5%BA%8F/%E7%9F%AD%E5%89%A7%E5%BD%B1%E8%A7%86%E5%B0%8F%E7%A8%8B%E5%BA%8F%E5%89%8D%E5%8F%B0juhecurl%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.gm7.org/archives/20353
- https://www.ddpoc.com/DVB-2024-8119.html
- https://cn-sec.com/archives/4818151.html
- https://cn-sec.com/archives/4826520.html
- https://www.gm7.org/archives/21516
- https://cn-sec.com/archives/2931183.html
- https://cn-sec.com/archives/3118943.html
- https://mp.weixin.qq.com/s/3WYJzQnjl8hP7oXVZUEQuA
