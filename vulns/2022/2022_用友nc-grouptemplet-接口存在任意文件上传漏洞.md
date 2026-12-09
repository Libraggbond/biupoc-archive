---
title: 用友NC /grouptemplet 接口存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: 用友NC
published: '2022-07-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8N8iMeNqdO7iiKUvRZqQ9sGxylcPm5WPD7fHkvKT0LGY9P-8KecZrB5hxHSQwcbcs7VP6TtwjGFDbfKRan5_YDTl9bPrxkcUMR_iI1r3jpkVDgvJMWY
references:
- https://blog.csdn.net/wan___she__pi/article/details/138317762
- https://qkl.seebug.org/vuldb/ssvid-99547
- https://cn-sec.com/archives/2696876.html
- https://blog.csdn.net/qq_36618918/article/details/137797293
- http://www.bmth666.cn/2023/09/08/%E7%94%A8%E5%8F%8BNC6-5-%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/index.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC_grouptemplet%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/poc/detail/4716
- https://cn-sec.com/archives/2659436.html
- https://github.com/onMey/yongyou/blob/main/grouptemplet_upload.py
---

# 用友NC /grouptemplet 接口存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8N8iMeNqdO7iiKUvRZqQ9sGxylcPm5WPD7fHkvKT0LGY9P-8KecZrB5hxHSQwcbcs7VP6TtwjGFDbfKRan5_YDTl9bPrxkcUMR_iI1r3jpkVDgvJMWY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：用友NC
- **收录日期**：2022-07-20
- **PoC 状态**：Not yet public

## 描述

NC Cloud是用友推出的大型企业数字化平台。用友Nccloud存在文件上传漏洞，攻击者可利用漏洞上传webshell，获得服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/wan___she__pi/article/details/138317762
- https://qkl.seebug.org/vuldb/ssvid-99547
- https://cn-sec.com/archives/2696876.html
- https://blog.csdn.net/qq_36618918/article/details/137797293
- http://www.bmth666.cn/2023/09/08/%E7%94%A8%E5%8F%8BNC6-5-%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/index.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC_grouptemplet%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/poc/detail/4716
- https://cn-sec.com/archives/2659436.html
- https://github.com/onMey/yongyou/blob/main/grouptemplet_upload.py
