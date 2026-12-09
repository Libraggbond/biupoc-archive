---
title: 蓝凌EIS智慧协同平台 /Mobile/mobile_send.aspx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: landray
product: 蓝凌EIS智慧协同平台
published: '2025-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/w7AMS-hLyo-1E9JcL3d-j_OOS62akro07cE9UaZB59Se1cPEkvrqdjG_olpkmMQLNMkrBGy37EgQvv-uMmWB3RFhrSXjZnhzBXI0LAgGq3S2PEhAxZHsfj0KSVO3
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0UniformEntry.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-19181).md
- https://mrxn.net/jswz/landray-eis-fl_define_edit-sqli.html
- https://blog.csdn.net/qq_36618918/article/details/135485555
- https://starmap.dbappsecurity.com.cn/info/6250
- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0rpt_listreport_definefield.aspx%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/0neOr2eR0/p/18723789
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0157501
- https://github.com/ibaiw/2024Hvv/blob/main/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0fl_define_flow_chart_show.aspx%20SQL%E6%B3%A8%E5%85%A5.md
- https://www.ddpoc.com/DVB-2023-5373.html
- https://xsx.tw/exploit/3430/
- https://cn-sec.com/archives/2544293.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E5%A4%9A%E4%B8%AA%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5.md
---

# 蓝凌EIS智慧协同平台 /Mobile/mobile_send.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/w7AMS-hLyo-1E9JcL3d-j_OOS62akro07cE9UaZB59Se1cPEkvrqdjG_olpkmMQLNMkrBGy37EgQvv-uMmWB3RFhrSXjZnhzBXI0LAgGq3S2PEhAxZHsfj0KSVO3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：蓝凌EIS智慧协同平台
- **收录日期**：2025-08-21
- **PoC 状态**：Not yet public

## 描述

蓝凌EIS智慧协同平台是一款广泛应用于企业协同办公的管理平台。该漏洞存在于/Mobile/mobile_send.aspx接口中，攻击者可以通过构造恶意的SQL语句注入参数，获取数据库版本信息或执行其他恶意操作，可能导致敏感数据泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0UniformEntry.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-19181).md
- https://mrxn.net/jswz/landray-eis-fl_define_edit-sqli.html
- https://blog.csdn.net/qq_36618918/article/details/135485555
- https://starmap.dbappsecurity.com.cn/info/6250
- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0rpt_listreport_definefield.aspx%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/0neOr2eR0/p/18723789
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0157501
- https://github.com/ibaiw/2024Hvv/blob/main/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0fl_define_flow_chart_show.aspx%20SQL%E6%B3%A8%E5%85%A5.md
- https://www.ddpoc.com/DVB-2023-5373.html
- https://xsx.tw/exploit/3430/
- https://cn-sec.com/archives/2544293.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E5%A4%9A%E4%B8%AA%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5.md
