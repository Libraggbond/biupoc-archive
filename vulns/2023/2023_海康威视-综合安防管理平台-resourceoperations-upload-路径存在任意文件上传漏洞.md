---
title: 海康威视-综合安防管理平台 /resourceOperations/upload 路径存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 海康威视
product: 海康威视综合安防管理平台
published: '2023-05-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wxUqTt5RUwWF3tdGJhHfQZsIIhslCtc3fEzM3EuAQ_awT2IeUM5qjClnzvtUTnno1qJffLoGQhnRUl7L80UwnMTMoN5BJLktzTxtgkViKh0nxLeA1OLU4-Hcm9qbHvjiKp1TbRp3zpQ77rokMg_SSelCJstJyk3rLaKqqHMTTe0
references:
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/2023-03/
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86iVMS%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%B3%BB%E7%BB%9FresourceOperations%E6%8E%A5%E5%8F%A3%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/y995zq/article/details/134513324
- https://net.xju.edu.cn/info/1158/1512.htm
- https://zhuanlan.zhihu.com/p/639514473
- https://www.ihonker.com/thread-32496-1-1.html
- https://developer.aliyun.com/article/1334065
- https://adm8n.github.io/%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86isecure%20center%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/HIKVISION-iVMS-8700%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-upload.action-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/iot/HIKVISION/HiKVISION%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20files%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
---

# 海康威视-综合安防管理平台 /resourceOperations/upload 路径存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wxUqTt5RUwWF3tdGJhHfQZsIIhslCtc3fEzM3EuAQ_awT2IeUM5qjClnzvtUTnno1qJffLoGQhnRUl7L80UwnMTMoN5BJLktzTxtgkViKh0nxLeA1OLU4-Hcm9qbHvjiKp1TbRp3zpQ77rokMg_SSelCJstJyk3rLaKqqHMTTe0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：海康威视综合安防管理平台
- **收录日期**：2023-05-25
- **PoC 状态**：Not yet public

## 描述

海康威视 IVMS-8700 的/eps/resourceOperations/upload接口存在安全问题，导致存在文件上传漏洞，远程攻击者可以利用该漏洞获取服务器完整权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/2023-03/
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86iVMS%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%B3%BB%E7%BB%9FresourceOperations%E6%8E%A5%E5%8F%A3%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/y995zq/article/details/134513324
- https://net.xju.edu.cn/info/1158/1512.htm
- https://zhuanlan.zhihu.com/p/639514473
- https://www.ihonker.com/thread-32496-1-1.html
- https://developer.aliyun.com/article/1334065
- https://adm8n.github.io/%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86isecure%20center%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/HIKVISION-iVMS-8700%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-upload.action-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/iot/HIKVISION/HiKVISION%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20files%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
