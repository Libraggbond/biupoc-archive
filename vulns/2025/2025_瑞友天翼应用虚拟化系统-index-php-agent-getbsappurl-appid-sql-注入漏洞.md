---
title: 瑞友天翼应用虚拟化系统 index.php /Agent/GetBSAppUrl/AppID SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,两高一弱2025,AI
vendor: 瑞友天翼
product: 瑞友天翼应用虚拟化系统
published: '2025-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AwCv3t8n2HbuoxJmb1gQXXupic4n1rcYX2g6Sb3y0m3Gh4xrvYKcFsjiYiE-NBEk5sRKfv1SNYzZJH1B2BdSLsqrJd0edvN9prxGHQKUTdZaDr0zECrBHzThzgGm-eNUxJdxi4kh2dbRcUhq9JhTmA
references:
- https://0xf4n9x.github.io/realor-tianyi-multiple-sqli2rce.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E7%91%9E%E5%8F%8B-%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F-GetBSAppUrl-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_43263566/article/details/142605377
- https://www.cnblogs.com/hetianlab/p/18281128
- https://zhuanlan.zhihu.com/p/629454176
- https://drun1baby.top/2024/06/07/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F-V7-0-5-1-%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://rivers.chaitin.cn/blog/cq94u010lnechd2449v0
- https://github.com/adysec/POC/blob/main/wpoc/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9Fappsave%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2741760.html
- https://www.saury.net/1926.html
- https://www.h3c.com/cn/d_202305/1844486_30003_0.htm
- https://zone.huoxian.cn/d/2738
- https://zone.ci/aliyun/ali_highrisk/10995.html
- https://x1lys.github.io/2024/07/31/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BCRCE%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/index.html
- https://peiqi.wgpsec.org/wiki/webapp/%E7%91%9E%E5%8F%8B/%E7%91%9E%E5%8F%8B%20%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F%20GetBSAppUrl%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
---

# 瑞友天翼应用虚拟化系统 index.php /Agent/GetBSAppUrl/AppID SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AwCv3t8n2HbuoxJmb1gQXXupic4n1rcYX2g6Sb3y0m3Gh4xrvYKcFsjiYiE-NBEk5sRKfv1SNYzZJH1B2BdSLsqrJd0edvN9prxGHQKUTdZaDr0zECrBHzThzgGm-eNUxJdxi4kh2dbRcUhq9JhTmA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,两高一弱2025,AI
- **影响产品**：瑞友天翼应用虚拟化系统
- **收录日期**：2025-08-08
- **PoC 状态**：Not yet public

## 描述

瑞友天翼应用虚拟化系统是一款应用虚拟化解决方案，广泛应用于企业信息化建设中。该漏洞存在于 /index.php/Agent/GetBSAppUrl/AppID 接口中，由于参数传入未进行有效过滤，攻击者可以通过构造恶意的SQL语句，利用该漏洞获取数据库中的敏感信息，甚至进一步控制数据库。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://0xf4n9x.github.io/realor-tianyi-multiple-sqli2rce.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E7%91%9E%E5%8F%8B-%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F-GetBSAppUrl-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_43263566/article/details/142605377
- https://www.cnblogs.com/hetianlab/p/18281128
- https://zhuanlan.zhihu.com/p/629454176
- https://drun1baby.top/2024/06/07/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F-V7-0-5-1-%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://rivers.chaitin.cn/blog/cq94u010lnechd2449v0
- https://github.com/adysec/POC/blob/main/wpoc/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9Fappsave%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2741760.html
- https://www.saury.net/1926.html
- https://www.h3c.com/cn/d_202305/1844486_30003_0.htm
- https://zone.huoxian.cn/d/2738
- https://zone.ci/aliyun/ali_highrisk/10995.html
- https://x1lys.github.io/2024/07/31/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BCRCE%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/index.html
- https://peiqi.wgpsec.org/wiki/webapp/%E7%91%9E%E5%8F%8B/%E7%91%9E%E5%8F%8B%20%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F%20GetBSAppUrl%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
