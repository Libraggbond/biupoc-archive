---
title: Interlib /interlib/loan/PictureUpload 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: Interlib
published: '2026-05-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/o0TiT0wAxLja0mCxh7zPb-RhGA1G1O6Zw_hc1LfCAkTipwyTL66mQenUWgff0C4-ac8rQNz-fvBCaSBduA3gGD6whzucN83HTK3X
references:
- https://security.bnu.edu.cn/ldgg/119819.html
- https://zone.ci/aliyun/ali_nonvd/243878.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://www.interlib.com.cn/tcweb/information/746
- https://peiqi.wgpsec.org/wiki/webapp/%E5%9B%BE%E5%88%9B%E8%BD%AF%E4%BB%B6/%E5%9B%BE%E5%88%9B%E8%BD%AF%E4%BB%B6%20%E5%9B%BE%E4%B9%A6%E9%A6%86%E7%AB%99%E7%BE%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
---

# Interlib /interlib/loan/PictureUpload 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o0TiT0wAxLja0mCxh7zPb-RhGA1G1O6Zw_hc1LfCAkTipwyTL66mQenUWgff0C4-ac8rQNz-fvBCaSBduA3gGD6whzucN83HTK3X) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：Interlib
- **收录日期**：2026-05-15
- **PoC 状态**：Not yet public

## 描述

Interlib（汇文文献信息服务系统）是一款广泛应用于高校图书馆、公共图书馆等机构的信息管理系统，提供图书采编、流通借阅、OPAC检索等核心功能。该系统基于Java开发，部署在Tomcat等应用服务器上。Interlib的 /interlib/loan/PictureUpload 接口存在文件上传漏洞，攻击者可通过构造包含路径穿越的name参数上传恶意jspx文件到Web根目录，实现远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.bnu.edu.cn/ldgg/119819.html
- https://zone.ci/aliyun/ali_nonvd/243878.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://www.interlib.com.cn/tcweb/information/746
- https://peiqi.wgpsec.org/wiki/webapp/%E5%9B%BE%E5%88%9B%E8%BD%AF%E4%BB%B6/%E5%9B%BE%E5%88%9B%E8%BD%AF%E4%BB%B6%20%E5%9B%BE%E4%B9%A6%E9%A6%86%E7%AB%99%E7%BE%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
