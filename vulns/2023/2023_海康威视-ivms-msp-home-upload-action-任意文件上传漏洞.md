---
title: 海康威视 iVMS /msp/home/upload.action 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 海康威视
product: 海康威视iVMS
published: '2023-12-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QcjLmtRDXndE3hhWLv5uznMBiYJcR4iuG2ABtTLetlsAAZLycPy4RZ7Iv033w7ENdy0qOo0Gh3ZPDYNxIs9DGuV69DyBNi7VLq7lgPjJhNjeXmOLp2YW4B-sG3TV
references:
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/2023-03/
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/HIKVISION-iVMS-8700%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-upload.action-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://developer.aliyun.com/article/1334065
- https://www.hikvision.com/en/support/download/software/ivms4200-series/
- https://peiqi.wgpsec.org/wiki/iot/HIKVISION/HIKVISION%20iVMS-8700%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20download%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.html
- https://blog.csdn.net/user_hs/article/details/146178867
- https://zhuanlan.zhihu.com/p/639514473
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/20200222/
- https://www.sltoq.com/itc/2023/1228/c16927a166933/page.htm
- https://net.xju.edu.cn/info/1158/1512.htm
---

# 海康威视 iVMS /msp/home/upload.action 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QcjLmtRDXndE3hhWLv5uznMBiYJcR4iuG2ABtTLetlsAAZLycPy4RZ7Iv033w7ENdy0qOo0Gh3ZPDYNxIs9DGuV69DyBNi7VLq7lgPjJhNjeXmOLp2YW4B-sG3TV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：海康威视iVMS
- **收录日期**：2023-12-08
- **PoC 状态**：Not yet public

## 描述

海康威视 iVMS在/msp/home/upload.action;getPic?&type=ios处存在任意文件上传漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/2023-03/
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/HIKVISION-iVMS-8700%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-upload.action-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://developer.aliyun.com/article/1334065
- https://www.hikvision.com/en/support/download/software/ivms4200-series/
- https://peiqi.wgpsec.org/wiki/iot/HIKVISION/HIKVISION%20iVMS-8700%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20download%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.html
- https://blog.csdn.net/user_hs/article/details/146178867
- https://zhuanlan.zhihu.com/p/639514473
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/20200222/
- https://www.sltoq.com/itc/2023/1228/c16927a166933/page.htm
- https://net.xju.edu.cn/info/1158/1512.htm
