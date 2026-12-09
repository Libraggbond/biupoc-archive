---
title: 金蝶云星空 BusinessDataService.BatchLoad.common.kdsvc 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: 金蝶
product: 金蝶云星空
published: '2025-07-15 12:00:29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pd05h6TLHXy1aeUvzv2cmiVb7EZsTSQWQg3BQKRH3trBr9jOz8iuPLBskPXmd7KZF_ax-SbLVXlycHQxOIpmfVHSoO1dbrh9g64sEANGHd5UrHlNB3xxRSUBJx0MK4C0B0kLuJXTr4yOeoWBWtA
references:
- https://www.wlaqsys.com/archives/13075
- https://github.com/zan8in/pocwiki/blob/main/%E9%87%91%E8%9D%B6%E6%98%9F%E7%A9%BA%E4%BA%91K3Cloud%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://www.secrss.com/articles/55737
- https://www.cnblogs.com/fuchangjiang/p/17678986.html
- https://stack.chaitin.com/techblog/detail/112
- https://www.lmboke.com/archives/jin-die-yun-xing-kong-fan-xu-lie-hua-yuan-cheng-dai-ma-zhi-xing-lou-dong
- https://zhuanlan.zhihu.com/p/644669676
- https://cloud.tencent.com/developer/article/2316150
- https://qkl.seebug.org/vuldb/ssvid-99706
- https://www.gksec.com/K3cloud_rce.html
- https://github.com/zan8in/wy876-POC/blob/main/%E9%87%91%E8%9D%B6/%E9%87%91%E8%9D%B6%E4%BA%91%E6%98%9F%E7%A9%BAUserService%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://it.shanghaitech.edu.cn/2024/0409/c8406a1093717/page.htm
- https://blog.csdn.net/yxr520yj/article/details/144836587
- https://developer.aliyun.com/article/1333681
- https://bbs.huaweicloud.com/blogs/420087
- https://cloud.tencent.com/developer/article/2353930
- https://github.com/izj007/wechat/blob/main/articles/%5B%E6%9E%81%E8%87%B4%E6%94%BB%E9%98%B2%E5%AE%9E%E9%AA%8C%E5%AE%A4%5D-2023-6-17-%E9%87%91%E8%9D%B6%E4%BA%91%E6%98%9F%E7%A9%BA%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20%E9%99%84%E6%A3%80%E6%B5%8BPPOC.md
- https://cn-sec.com/archives/4249332.html
- https://www.wlaqsys.com/archives/13067
- https://nosec.org/m/share/5895.html
---

# 金蝶云星空 BusinessDataService.BatchLoad.common.kdsvc 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pd05h6TLHXy1aeUvzv2cmiVb7EZsTSQWQg3BQKRH3trBr9jOz8iuPLBskPXmd7KZF_ax-SbLVXlycHQxOIpmfVHSoO1dbrh9g64sEANGHd5UrHlNB3xxRSUBJx0MK4C0B0kLuJXTr4yOeoWBWtA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：金蝶云星空
- **收录日期**：2025-07-15 12:00:29
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wlaqsys.com/archives/13075
- https://github.com/zan8in/pocwiki/blob/main/%E9%87%91%E8%9D%B6%E6%98%9F%E7%A9%BA%E4%BA%91K3Cloud%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://www.secrss.com/articles/55737
- https://www.cnblogs.com/fuchangjiang/p/17678986.html
- https://stack.chaitin.com/techblog/detail/112
- https://www.lmboke.com/archives/jin-die-yun-xing-kong-fan-xu-lie-hua-yuan-cheng-dai-ma-zhi-xing-lou-dong
- https://zhuanlan.zhihu.com/p/644669676
- https://cloud.tencent.com/developer/article/2316150
- https://qkl.seebug.org/vuldb/ssvid-99706
- https://www.gksec.com/K3cloud_rce.html
- https://github.com/zan8in/wy876-POC/blob/main/%E9%87%91%E8%9D%B6/%E9%87%91%E8%9D%B6%E4%BA%91%E6%98%9F%E7%A9%BAUserService%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://it.shanghaitech.edu.cn/2024/0409/c8406a1093717/page.htm
- https://blog.csdn.net/yxr520yj/article/details/144836587
- https://developer.aliyun.com/article/1333681
- https://bbs.huaweicloud.com/blogs/420087
- https://cloud.tencent.com/developer/article/2353930
- https://github.com/izj007/wechat/blob/main/articles/%5B%E6%9E%81%E8%87%B4%E6%94%BB%E9%98%B2%E5%AE%9E%E9%AA%8C%E5%AE%A4%5D-2023-6-17-%E9%87%91%E8%9D%B6%E4%BA%91%E6%98%9F%E7%A9%BA%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20%E9%99%84%E6%A3%80%E6%B5%8BPPOC.md
- https://cn-sec.com/archives/4249332.html
- https://www.wlaqsys.com/archives/13067
- https://nosec.org/m/share/5895.html
