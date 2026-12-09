---
title: 用友U8 Cloud esnserver 存在任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: 用友
product: 用友U8 Cloud
published: '2024-10-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pXDVPosA1qJL5oGtrU9Hq0t0yXZW6pYWqXZc-1pF8e7r-PuqZdYV17_K-3vY5J81GPz_YKNAs9vpBVQF5w25WAwWOcOqQwvkzgI3ST2mXO27TA
references:
- https://ddpoc.com/DVB-2024-8327.html
- https://www.secevery.com/toBugInfo?id=1866783711184076802
- https://cn-sec.com/archives/3274241.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-U8-cloud-upload.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17793738.html
- https://blog.csdn.net/qq_34780861/article/details/137263288
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20U8%20cloud%20upload.jsp%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://wiki.tntsec.com/docs/bug/oa/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8BU8%20cloud%E5%AD%98%E5%9C%A8upload%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://stack.chaitin.com/vuldb/detail/84582fab-0898-4b8e-b89a-45887fa9016b
- https://www.h3c.com/cn/d_202411/2299741_30003_0.htm
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 用友U8 Cloud esnserver 存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pXDVPosA1qJL5oGtrU9Hq0t0yXZW6pYWqXZc-1pF8e7r-PuqZdYV17_K-3vY5J81GPz_YKNAs9vpBVQF5w25WAwWOcOqQwvkzgI3ST2mXO27TA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-10-16
- **PoC 状态**：Not yet public

## 描述

用友U8Cloud是用友针对企业级市场推出的云ERP整体解决方案，它全面支持集团管理、异地经营，集采集销多组织业务协同、多工厂制造、人力资源集团管理与服务、客户O2O商业创新。用友U8cloud前台任意文件上传导致远程命令执行漏洞。未经授权攻击者通过漏洞上传任意文件，最终可以获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2024-8327.html
- https://www.secevery.com/toBugInfo?id=1866783711184076802
- https://cn-sec.com/archives/3274241.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-U8-cloud-upload.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17793738.html
- https://blog.csdn.net/qq_34780861/article/details/137263288
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20U8%20cloud%20upload.jsp%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://wiki.tntsec.com/docs/bug/oa/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8BU8%20cloud%E5%AD%98%E5%9C%A8upload%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://stack.chaitin.com/vuldb/detail/84582fab-0898-4b8e-b89a-45887fa9016b
- https://www.h3c.com/cn/d_202411/2299741_30003_0.htm
- https://zhuanlan.zhihu.com/p/1932214870562047555
