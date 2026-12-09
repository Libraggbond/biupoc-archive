---
title: 泛微e-cology list 前台SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微e-cology
published: '2025-07-10 15:06:48'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ltd5B_n16Q4T0nwu7sVSzbwIQXxBWIZ666K2LnPFfd91OHgxjAO6vAVsuajA3bsh_Ogb8nyLyN4UNuOdpcJcWq6oFP4
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-e-cology-FileDownloadForOutDoc%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://bbs.chaitin.cn/topic/629
- https://blog.csdn.net/wuwenshequ/article/details/142184860
- https://github.com/winterwolf32/CVE-S---Penetration_Testing_POC-/blob/master/%E6%B3%9B%E5%BE%AE%20e-cology%20OA%20%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.aliyun.com/product/news/15034
- https://cloud.tencent.com/developer/article/2443506
- https://www.cnblogs.com/ffx1/p/12653555.html
- https://it.shanghaitech.edu.cn/2025/0416/c8406a1110084/page.htm
- https://www.secrss.com/articles/54070
- https://cn-sec.com/archives/1871850.html
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/01-CMS%E6%BC%8F%E6%B4%9E/%E6%B3%9B%E5%BE%AE/%E6%B3%9B%E5%BE%AEe-cology%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/pursue-security/p/17677247.html
- https://zhuanlan.zhihu.com/p/653810927
- https://www.aqtd.com/nd.jsp?id=4452
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology%E6%8E%A5%E5%8F%A3HrmService%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/1521478
- https://blog.csdn.net/weixin_43981050/article/details/131679936
- https://zhi.oscs1024.com/category/%E6%BC%8F%E6%B4%9E/page/8
---

# 泛微e-cology list 前台SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ltd5B_n16Q4T0nwu7sVSzbwIQXxBWIZ666K2LnPFfd91OHgxjAO6vAVsuajA3bsh_Ogb8nyLyN4UNuOdpcJcWq6oFP4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微e-cology
- **收录日期**：2025-07-10 15:06:48
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-e-cology-FileDownloadForOutDoc%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://bbs.chaitin.cn/topic/629
- https://blog.csdn.net/wuwenshequ/article/details/142184860
- https://github.com/winterwolf32/CVE-S---Penetration_Testing_POC-/blob/master/%E6%B3%9B%E5%BE%AE%20e-cology%20OA%20%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.aliyun.com/product/news/15034
- https://cloud.tencent.com/developer/article/2443506
- https://www.cnblogs.com/ffx1/p/12653555.html
- https://it.shanghaitech.edu.cn/2025/0416/c8406a1110084/page.htm
- https://www.secrss.com/articles/54070
- https://cn-sec.com/archives/1871850.html
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/01-CMS%E6%BC%8F%E6%B4%9E/%E6%B3%9B%E5%BE%AE/%E6%B3%9B%E5%BE%AEe-cology%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/pursue-security/p/17677247.html
- https://zhuanlan.zhihu.com/p/653810927
- https://www.aqtd.com/nd.jsp?id=4452
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology%E6%8E%A5%E5%8F%A3HrmService%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/1521478
- https://blog.csdn.net/weixin_43981050/article/details/131679936
- https://zhi.oscs1024.com/category/%E6%BC%8F%E6%B4%9E/page/8
